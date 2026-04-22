#run_scenario(csv_data)
from itertools import count
from numpy import block
from ertms_message import RADIO_COMMON_PREFIX_FIELDS
from ertms_message import RADIO_MESSAGE_SCHEMAS
import Track_to_Train_packets
import ertms_field
import packet_decoder as PD
import logging
QUIET_MODE = True


def qprint(*args, **kwargs):
    if not QUIET_MODE:
        print(*args, **kwargs)


logger = logging.getLogger(__name__)


#TESTER PARTE 2.0 - RM e TG

# ============================================================
# ETCS TEST HARNESS – RM + FSK (Radio Messages & Balise Telegrams)
# ============================================================

# ------------------------------------------------------------
# Utility di base (le tue)
# ------------------------------------------------------------
def hex_to_bits(hex_str):
    if not hex_str:
        return ""
    clean_hex = "".join(c for c in str(hex_str) if c in "0123456789ABCDEFabcdef")
    return bin(int(clean_hex, 16))[2:].zfill(len(clean_hex) * 4)


def get_bits(bit_stream, start, length):
    segment = bit_stream[start:start + length]
    return int(segment, 2) if len(segment) == length else None

def check_condition(condition, values):
    """
    Valuta condizioni ETCS per il decoder.
    - Le condizioni strutturate (dict) sono IGNORED
      perché usate solo dal viewer/UI.
    """

    # ✅ CONDIZIONE STRUTTURATA (viewer-only)
    if isinstance(condition, dict):
        return True

    # ✅ sempre vero
    if condition == "always":
        return True

    # ✅ se non è una stringa valida
    if not isinstance(condition, str):
        return False

    # ✅ Caso semplice: nome di variabile
    if condition.isidentifier():
        return values.get(condition, 0) == 1

    # ✅ Caso composto
    try:
        local_vars = {}
        for token in condition.replace("==", " ").replace("or", " ").replace("and", " ").split():
            if token.isidentifier():
                local_vars[token] = values.get(token, 0)
        return eval(condition, {}, local_vars)
    except Exception:
        return False


def safe_print_field(indent, field, value, label):
    if value is None:
        qprint(f"{indent}{field.name:16s}: <end of packet>")
    else:
        qprint(f"{indent}{field.name:16s}: {value:>8} -> {label}")


def decode_packet_header(bits, pos):
    header = {}
    qprint("  ─ PACKET HEADER")
    for field in Track_to_Train_packets.PACKET_COMMON_HEADER_FIELDS:
        value, pos = read_field(field, bits, pos)
        label = translate_value(field, value)
        header[field.name] = value

        if value is None:
            qprint(f"    {field.name:12s}: <end of stream>")
            return header, pos

        qprint(f"    {field.name:12s}: {value:>6} -> {label}")

    return header, pos


# ------------------------------------------------------------
# Decodifica ETCS Packets Header
# ------------------------------------------------------------

def decode_packet_body(bits, pos, packet_cls, l_packet, packet_start, decoded_packet=None):

    schema = packet_cls
    if decoded_packet is None:
        decoded_packet = {}

    qprint(f"  ─ PACKET BODY ({schema.name})")

    body = decoded_packet.setdefault("body", {})
    body.setdefault("SECTIONS", [])

    decoder = PD.PacketDecoder(
        bits,
        pos,
        packet_start,
        l_packet,
        get_bits,
        safe_print_field,
        translate_value,
    )

    try:
        # ------------------------------------------------
        # 1. CAMPi LINEARI INIZIALI
        # ------------------------------------------------
        decoder.decode_fields(schema.fields, body)

        # ------------------------------------------------
        # 2. PRE-LOOP (solo Packet 27 e simili)
        # ------------------------------------------------
        if getattr(schema, "pre_loop", False):
            body["BASE_DIFF"] = []
            diff = {}

            decoder.decode_fields(getattr(schema, "tail_fields", []), diff)

            for block in getattr(schema, "conditional_blocks", []):
                cond = block.get("if")
                if cond == "always" or check_condition(cond, diff):
                    decoder.decode_fields(block["fields"], diff)

            body["BASE_DIFF"].append(diff)

        # ------------------------------------------------
        # 3. LOOP PRINCIPALE (N_ITER)
        # ------------------------------------------------
        for loop in getattr(schema, "loops", []):
            count_field = loop["count_field"]
            count = decoder.values_read.get(count_field, 0)

            if count > 0:
                qprint(f"\n    🔁 LOOP {count_field} × {count}")

            for k in range(count):
                qprint(f"      ─ iteration {k}")
                section = {"INDEX": k, "DIFFS": []}
                body["SECTIONS"].append(section)

                decoder.decode_fields(loop["fields"], section)

                # conditional_fields (es. Packet 15)
                for cond_name, cond_fields in loop.get("conditional_fields", {}).items():
                    if section.get(cond_name, 0) == 1:
                        qprint(f"        ↳ condition {cond_name}=1")
                        decoder.decode_fields(cond_fields, section)

                # subloops (Packet 27)
                for subloop in loop.get("loops", []):
                    sub_count = section.get(subloop["count_field"], 0)
                    qprint(f"        🔁 SUBLOOP {subloop['count_field']} × {sub_count}")

                    for m in range(sub_count):
                        diff = {"INDEX": m}
                        decoder.decode_fields(subloop["fields"], diff)

                        for blk in subloop.get("conditional_blocks", []):
                            cond = blk.get("if")
                            if cond == "always" or check_condition(cond, diff):
                                decoder.decode_fields(blk["fields"], diff)

                        section["DIFFS"].append(diff)

        # ------------------------------------------------
        # 4. POST-LOOP TAIL FIELDS (OBBLIGATORI!)
        #    → QUI SI SISTEMA PACKET 15
        # ------------------------------------------------
        if not getattr(schema, "pre_loop", False):
            decoder.decode_fields(getattr(schema, "tail_fields", []), body)

            for block in getattr(schema, "conditional_blocks", []):
                if "flag" in block:
                    flag = decoder.read(block["flag"])
                    safe_print_field(
                        "              ",
                        block["flag"],
                        flag,
                        translate_value(block["flag"], flag),
                    )
                    if flag == 1:
                        decoder.decode_fields(block["fields"], body)

                elif "if" in block:
                    if check_condition(block["if"], decoder.values_read):
                        qprint(f"        ↳ condition {block['if']}=1")
                        decoder.decode_fields(block["fields"], body)

    except StopIteration:
        # fine anticipata del packet (stream corto)
        pass

    # ------------------------------------------------
    # 5. ALLINEAMENTO FINALE
    # ------------------------------------------------
    decoder.align_end()

    # (facoltativo ma utilissimo in debug)
    if decoder.pos != packet_start + l_packet:
        qprint("  ⚠️ Packet length mismatch (decoder realigned)")

    qprint(f"\n  ─ packet body decoded\n")
    return decoder.pos

# ------------------------------------------------------------
# Helper per lettura di un ERTMSField
# ------------------------------------------------------------
def read_field(field, bits, pos):
    value = get_bits(bits, pos, field.bits)
    return value, pos + field.bits



def translate_value(field, value):
    if value is None:
        return "ERROR"

    values = getattr(field, "values", None)
    if not values:
        return str(value)

    entry = values.get(value)
    if entry is None:
        return f"{value} (unknown)"

    # ✅ CASO 1: nuovo formato (dict)
    if isinstance(entry, dict):
        label = entry.get("label", str(value))
        valid = entry.get("valid", True)
        return label if valid else f"{label} ❌"

    # ✅ CASO 2: vecchio formato (stringa)
    if isinstance(entry, str):
        return entry

    # ✅ fallback di sicurezza
    return str(entry)



# ------------------------------------------------------------
# RADIO MESSAGE PREFIX
# ------------------------------------------------------------


def decode_radio_message(bits, decoded_packets):
    pos = 0
    if QUIET_MODE:
            decoded_packets.clear()  # lascia solo header/body

    # ------------------------------------------------------------
    # RADIO MESSAGE PREFIX
    # ------------------------------------------------------------
    logger.debug("🟦 RADIO MESSAGE PREFIX")
    decoded_prefix = {}

    for field in RADIO_COMMON_PREFIX_FIELDS:
        value, pos = read_field(field, bits, pos)
        label = translate_value(field, value)
        decoded_prefix[field.name] = value

        if value is None:
            qprint(f"{field.name:15s}: <end of stream>")
            return {
                "prefix": decoded_prefix,
                "schema": None,
                "body": {},
                "packets": decoded_packets,
            }

        logger.debug("%s: %s -> %s", field.name, value, label)

    nid_message = decoded_prefix.get("NID_MESSAGE")
    schema_cls = RADIO_MESSAGE_SCHEMAS.get(nid_message)

    # ✅ body SEMPRE inizializzato
    decoded_body = {}

    if not schema_cls:
        qprint("\n⚠️  No RM schema defined\n")
        return {
            "prefix": decoded_prefix,
            "schema": None,
            "body": decoded_body,
            "packets": decoded_packets,
        }

    # ------------------------------------------------------------
    # RADIO MESSAGE BODY
    # ------------------------------------------------------------
    logger.debug("END RADIO MESSAGE")

    for field in schema_cls.fields:
        value, pos = read_field(field, bits, pos)
        label = translate_value(field, value)

        if value is None:
            qprint(f"{field.name:15s}: <end of stream>")
            break

        decoded_body[field.name] = value
        logger.debug("%s: %s -> %s", field.name, value, label)

    # ------------------------------------------------------------
    # PACKETS
    # ------------------------------------------------------------

    qprint("\n🟨 PACKETS")
    total_bits = len(bits)

    while pos + 8 <= total_bits:
        packet_start = pos
        header, new_pos = decode_packet_header(bits, pos)

        nid_packet = header.get("NID_PACKET")
        l_packet = header.get("L_PACKET")

        if l_packet is None:

            qprint("  ─ End of packet stream")
            break

        packet_cls = Track_to_Train_packets.PACKET_SCHEMAS.get(nid_packet)
        if not packet_cls:
            qprint(f"  ⚠️ Unknown packet {nid_packet}, skip")
            break

        decoded_packet = {
            "header": header,
            "body": {}
        }

        pos = decode_packet_body(
            bits,
            new_pos,
            packet_cls,
            l_packet,
            packet_start,
            decoded_packet
        )

        decoded_packets.append(decoded_packet)

    qprint("\n✅ END RADIO MESSAGE\n")

    # ✅ RITORNO FINALE (OBBLIGATORIO)
    return {
        "prefix": decoded_prefix,
        "schema": schema_cls,
        "body": decoded_body,
        "packets": decoded_packets,
    }


def decode_fsk_telegram(bits):
    pos = 0
    qprint("🟦 BALISE TELEGRAM HEADER (FSK)")

    # ------------------------------------------------
    # TELEGRAM HEADER
    # ------------------------------------------------
    for field in ertms_field.TELEGRAM_HEADER_FIELDS:
        value, pos = read_field(field, bits, pos)
        label = translate_value(field, value)

        if value is None:
            qprint(f"{field.name:15s}: <end of stream>")
            return

        logger.debug("%s: %s -> %s", field.name, value, label)

    # ------------------------------------------------
    # PACKETS
    # ------------------------------------------------
    logger.debug("PACKETS")
    total_bits = len(bits)

    while pos + ertms_field.NID_PACKET.bits <= total_bits:
        packet_start = pos

        # ------------------------------------------------
        # Read ONLY NID_PACKET first
        # ------------------------------------------------
        nid_packet, pos = read_field(ertms_field.NID_PACKET, bits, pos)
        qprint("  ─ PACKET HEADER")
        qprint(f"    NID_PACKET  : {nid_packet:>6} -> {nid_packet}")

        # ------------------------------------------------
        # ✅ PACKET 255 — End of Information (BG only)
        # ------------------------------------------------
        if nid_packet == 255:
            qprint("    <End of Information>")
            qprint("\n✅ END OF PACKET STREAM\n")
            break

        # =================================================
        # PACKET 0 — Virtual Balise Cover marker
        # =================================================
        if nid_packet == 0:
            qprint("  ─ PACKET BODY (Virtual Balise Cover marker)")
            value, pos = read_field(ertms_field.NID_VBCMK, bits, pos)
            qprint(f"              NID_VBCMK       : {value:>8} -> {value}")
            continue  # padding / next packet

        # ------------------------------------------------
        # Standard packet header (only if NOT 255)
        # ------------------------------------------------
        header = {"NID_PACKET": nid_packet}

        for field in (ertms_field.Q_DIR, ertms_field.L_PACKET):
            value, pos = read_field(field, bits, pos)
            label = translate_value(field, value)
            header[field.name] = value

            if value is None:

                qprint(f"    {field.name:12s}: <end of stream>")
                qprint("\n✅ END OF PACKET STREAM\n")
                return
            
            qprint(f"    {field.name:12s}: {value:>6} -> {label}")

        l_packet = header["L_PACKET"]

        # ------------------------------------------------
        # Resolve packet schema
        # ------------------------------------------------
        packet_cls = Track_to_Train_packets.PACKET_SCHEMAS.get(nid_packet)
        if not packet_cls:
            logger.warning("Unknown packet %s", nid_packet)
            break

        decoded_packet = {
            "header": header,
            "body": {}
        }

        # ------------------------------------------------
        # Decode packet body (standard ETCS packet)
        # ------------------------------------------------
        pos = decode_packet_body(
            bits,
            pos,
            packet_cls,
            l_packet,
            packet_start,
            decoded_packet
        )

    qprint("\n✅ END TELEGRAM\n")


# ------------------------------------------------------------
# DISPATCHER: decide se RM o FSK
# ------------------------------------------------------------
def process_line(line, decoded_packets):

    qprint("=" * 100)
    qprint(line)

    parts = line.strip("#").split(",")
    if len(parts) < 4:

        qprint("❌ Linea non valida")
        return

    type_tag = parts[1]
    hex_payload = parts[3]

    bits = hex_to_bits(hex_payload)

    qprint(f"\nTotal bits: {len(bits)}\n")

    if type_tag == "RM":
        decode_radio_message(bits, decoded_packets)
    elif type_tag == "FSK":
        decode_fsk_telegram(bits)
    else:
        qprint(f"⚠️ Tipo sconosciuto: {type_tag}")




# ------------------------------------------------------------
# DATI DI TEST (come li hai forniti)
# ------------------------------------------------------------
test_lines = [
    "#3.0,FSK,,A10280200064C30060203E06401AE903C115FFF00C322B81A06F3FF006420037FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC,",
    "#4.0,FSK,,A11300200064FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC,",
    "#4.0,RM,,02030000000028001928004F,",
    "#4.0,RM,,03160000000008001921E842E01FF880FA40C00C8000E02800A0FA14000C8402008B006FFA01344200B0886D06F00000A04083403100000A0830620500B4120000A200009B6A015406C000001014102AA0000281F4000001,",
    "#4.0,RM,,0602800000000800193F,",
    "#4.0,RM,,080380000000080019200000001F,",
    "#4.0,RM,,09048000000028001921E810A0A16803E807,",
    "#4.0,RM,,0F03C00000002800192AC000000F3F,",
    "#4.0,RM,,10028000000008001923,",
    "#4.0,RM,,12028000000008001923,",
    "#4.0,RM,,18044000003A68001922A80DA00092C07F,",
    "#4.0,RM,,1B0380000000080019200000085F,",
    "#4.0,RM,,1C038000000028001920000115DF,",
    "#4.0,RM,,2002C0000000080019287F,",
    "#4.0,RM,,210500000000080019280FA0780423FFFE000001,",
    "#4.0,RM,,2204000000000800192812C0001001BF,"
]

# ------------------------------------------------------------
# ESECUZIONE TEST
# ------------------------------------------------------------


if __name__ == "__main__":
    decoded_packets = []
    for line in test_lines:
        process_line(line, decoded_packets)

import sys

sys.stdout = open("decode_output.txt", "w", encoding="utf-8")

# esegui normalmente il tuo scenario
decoded_packets = []
for line in test_lines:
    process_line(line, decoded_packets)

sys.stdout.close()


def decode_hex_telegram(hex_payload: str, msg_type: str):
    """
    Decodifica un telegramma ERTMS.
    msg_type: "RM" o "FSK"
    """
    bits = hex_to_bits(hex_payload)
    decoded_packets = []

    if msg_type == "RM":
        decode_radio_message(bits, decoded_packets)
    elif msg_type == "FSK":
        decode_fsk_telegram(bits)
    else:
        raise ValueError("Tipo di messaggio non riconosciuto")

    return decoded_packets





