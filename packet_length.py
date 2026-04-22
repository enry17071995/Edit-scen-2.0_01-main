
def calculate_l_packet(packet: dict) -> int:
    """
    Calcola L_PACKET (in bit) per un pacchetto ETCS Track-to-Train.
    """

    schema = packet["schema"]
    body = packet.get("body", {})
    header = packet.get("header", {})

    bits = 0

    # -------------------------------------------------
    # 1️⃣ HEADER ETCS (sempre incluso)
    # -------------------------------------------------
    for field in schema.packet_header_fields:
        bits += field.bits

    # -------------------------------------------------
    # 2️⃣ CAMPI BASE
    # -------------------------------------------------
    for field_def in schema.fields:
        if isinstance(field_def, dict):
            field = field_def["field"]
        else:
            field = field_def

        bits += field.bits


    # -------------------------------------------------
    # 3️⃣ LOOPS
    # -------------------------------------------------
    for loop in getattr(schema, "loops", []):
        count_field = loop["count_field"]
        count = body.get(count_field, 0)

        for _ in range(count):
            for field in loop["fields"]:
                bits += field.bits

            # conditional_fields nei loop
            for ctrl, dep_fields in loop.get("conditional_fields", {}).items():
                if body.get(ctrl, 0) == 1:
                    for field in dep_fields:
                        bits += field.bits

            # sub-loops (Packet 27, 51, ecc.)
            for subloop in loop.get("loops", []):
                sub_count = body.get(subloop["count_field"], 0)
                for _ in range(sub_count):
                    for field in subloop["fields"]:
                        bits += field.bits

    # -------------------------------------------------
    # 4️⃣ TAIL FIELDS
    # -------------------------------------------------
    for field in getattr(schema, "tail_fields", []):
        bits += field.bits

    for block in getattr(schema, "conditional_blocks", []):
        cond = block.get("if")
        if cond == "always":
            for field in block.get("fields", []):
                bits += field.bits
        elif cond and body.get(cond, 0) == 1:
            for field in block.get("fields", []):
                bits += field.bits

    return bits
