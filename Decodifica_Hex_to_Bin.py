def hex_to_bits(hex_str):
    if not hex_str: return ""
    try:
        # PULIZIA TOTALE: rimuove spazi, virgole e newline che sporcano la conversione
        clean_hex = "".join(c for c in str(hex_str) if c in "0123456789ABCDEFabcdef")
        return bin(int(clean_hex, 16))[2:].zfill(len(clean_hex) * 4)
    except Exception:
        return ""

def get_bits(bit_stream, start, length):
    segment = bit_stream[start : start + length]
    return int(segment, 2) if len(segment) == length else 0