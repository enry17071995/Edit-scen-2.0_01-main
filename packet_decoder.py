# packet_decoder.py

class PacketDecoder:
    def __init__(
        self,
        bits,
        start_pos,
        packet_start,
        l_packet,
        get_bits,
        safe_print_field,
        translate_value,
    ):
        self.bits = bits
        self.pos = start_pos
        self.packet_start = packet_start
        self.l_packet = l_packet

        self.get_bits = get_bits
        self.safe_print_field = safe_print_field
        self.translate_value = translate_value

        self.values_read = {}

    # -------------------------------------------------
    # Read a single ETCS field from bitstream
    # -------------------------------------------------
    def read(self, field):
        value = self.get_bits(self.bits, self.pos, field.bits)
        self.pos += field.bits
        self.values_read[field.name] = value
        return value

    # -------------------------------------------------
    # ✅ FIXED: decode_fields IS NOW A CLASS METHOD
    # -------------------------------------------------
    def decode_fields(self, fields, out_dict, indent="              "):
        for field_def in fields:

            # ✅ support logical fields (dict)
            if isinstance(field_def, dict):
                field = field_def["field"]   # real ERTMSField
                key = field_def["key"]       # logical key (N_ITER_N, ...)
            else:
                field = field_def
                key = field.name

            value = self.read(field)

            # ✅ store using logical key
            out_dict[key] = value

            # ✅ print using the real ETCS field
            self.safe_print_field(
                indent,
                field,
                value,
                self.translate_value(field, value),
            )

            if value is None:
                self.align_end()
                raise StopIteration

    # -------------------------------------------------
    # Align decoder at end of packet
    # -------------------------------------------------
    def align_end(self):
        self.pos = self.packet_start + self.l_packet
