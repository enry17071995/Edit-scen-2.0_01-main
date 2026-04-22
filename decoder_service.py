import Decodifica_Hex_to_Bin as DHTB
from typing import Dict
from ertms_field import TELEGRAM_HEADER_FIELDS
import Edit_scen_BASE



def decode_bg_header_from_hex(telegram_hex: str) -> Dict[str, int]:
    bits = DHTB.hex_to_bits(telegram_hex)
    if not bits:
        return {}

    pos = 0
    header = {}

    for field in TELEGRAM_HEADER_FIELDS:
        value = int(bits[pos:pos + field.bits], 2)
        header[field.name] = value
        pos += field.bits

    return header


def update_bg_header_in_telegram_hex(
    telegram_hex: str,
    header_values: Dict[str, int]
) -> str:

    header_bits = []

    for field in TELEGRAM_HEADER_FIELDS:
        if field.name not in header_values:
            raise ValueError(f"Campo mancante: {field.name}")

        value = int(header_values[field.name])
        max_value = (1 << field.bits) - 1

        if not (0 <= value <= max_value):
            raise ValueError(
                f"Valore non valido per {field.name}: {value} (atteso 0..{max_value})"
            )

        header_bits.append(format(value, f"0{field.bits}b"))

    header_bitstream = "".join(header_bits)

    full_bits = DHTB.hex_to_bits(telegram_hex)
    if len(full_bits) < len(header_bitstream):
        full_bits = full_bits.ljust(len(header_bitstream), "0")

    updated_bits = header_bitstream + full_bits[len(header_bitstream):]

    # padding su nibble
    padding = (-len(updated_bits)) % 4
    if padding:
        updated_bits += "0" * padding

    if not updated_bits:
        return ""

    hex_length = len(updated_bits) // 4
    return f"{int(updated_bits, 2):0{hex_length}X}"

def normalize_bg_user_bits_padding(hex_str: str, total_nibbles: int = 256) -> str:
    """
    Normalizza un telegramma BG portandolo alla lunghezza fisica Eurobalise FSK.
    - Lunghezza finale: total_nibbles (default 256 hex = ~1023 bit)
    - Padding: 'F'
    - Terminatore: ultimo nibble sempre 'C'
    Ritorna sempre una stringa HEX valida ETCS.
    """
    if not hex_str:
        return ""
    # pulizia
    hex_str = "".join(hex_str.split()).upper()
    # rimuove eventuale padding precedente (F finali)
    while hex_str.endswith("F"):
        hex_str = hex_str[:-1]
    # assicura presenza del terminatore C
    if not hex_str.endswith("C"):
        hex_str += "C"
    # separa payload e terminatore
    payload = hex_str[:-1]  # tutto tranne l'ultimo C
    # calcola quanti nibble di padding servono
    pad_len = total_nibbles - len(payload) - 1
    # protezione (payload troppo lungo)
    if pad_len < 0:
        raise ValueError(
            f"User bits troppo lunghi: {len(hex_str)} nibble > {total_nibbles}"
        )
    # ricostruzione finale
    return payload + ("F" * pad_len) + "C"

def decode_hex_telegram(hex_payload: str, msg_type: str):
    """
    Decodifica un telegramma ERTMS.
    msg_type: "RM" o "FSK"
    """
    bits = Edit_scen_BASE.hex_to_bits(hex_payload)
    decoded_packets = []

    if msg_type == "RM":
        Edit_scen_BASE.decode_radio_message(bits, decoded_packets)
    elif msg_type == "FSK":
        Edit_scen_BASE.decode_fsk_telegram(bits)
    else:
        raise ValueError("Tipo di messaggio non riconosciuto")

    return decoded_packets