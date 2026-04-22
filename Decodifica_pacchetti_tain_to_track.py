"""Decodifica pacchetti Train to Track (versione attuale del progetto)."""

import Decodifica_Hex_to_Bin as DHTB

def decode_pt0(bits):
    """
    Packet 0 – Position Report (Train to Track) Subset-026 §7.4.3.1
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "L_PACKET":   DHTB.get_bits(bits, 8, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 21, 2),
    }

    ptr = 23

    # ---------------------------------------------------------
    # Last relevant balise group
    # ---------------------------------------------------------
    data["NID_LRBG"] = {
        "NID_C":  DHTB.get_bits(bits, ptr, 10),
        "NID_BG": DHTB.get_bits(bits, ptr + 10, 14),
    }
    ptr += 24

    data.update({
        "D_LRBG":      DHTB.get_bits(bits, ptr, 15),
        "Q_DIRLRBG":   DHTB.get_bits(bits, ptr + 15, 2),
        "Q_DLRBG":     DHTB.get_bits(bits, ptr + 17, 2),
        "L_DOUBTOVER": DHTB.get_bits(bits, ptr + 19, 15),
        "L_DOUBTUNDER":DHTB.get_bits(bits, ptr + 34, 15),
    })
    ptr += 49

    # ---------------------------------------------------------
    # Train length information
    # ---------------------------------------------------------
    data["Q_LENGTH"] = DHTB.get_bits(bits, ptr, 2)
    ptr += 2

    # Only if train integrity confirmed
    if data["Q_LENGTH"] in (1, 2):
        data["L_TRAININT"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15

    # ---------------------------------------------------------
    # Speed and direction
    # ---------------------------------------------------------
    data.update({
        "V_TRAIN":    DHTB.get_bits(bits, ptr, 7),
        "Q_DIRTRAIN": DHTB.get_bits(bits, ptr + 7, 2),
    })
    ptr += 9

    # ---------------------------------------------------------
    # Mode and level
    # ---------------------------------------------------------
    data.update({
        "M_MODE":  DHTB.get_bits(bits, ptr, 4),
        "M_LEVEL": DHTB.get_bits(bits, ptr + 4, 3),
    })
    ptr += 7

    # ---------------------------------------------------------
    # Only if M_LEVEL = NTC
    # ---------------------------------------------------------
    if data["M_LEVEL"] == 1:   # NTC
        data["NID_NTC"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8

    return data

def decode_pt1(bits):
    """
    Packet 1 – Position Report based on two balise groups (Train to Track) Subset-026 §7.4.3.2
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "L_PACKET":   DHTB.get_bits(bits, 8, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 21, 2),
    }
    ptr = 23
    # ---------------------------------------------------------
    # Last relevant balise group (LRBG)
    # ---------------------------------------------------------
    data["NID_LRBG"] = {
        "NID_C":  DHTB.get_bits(bits, ptr, 10),
        "NID_BG": DHTB.get_bits(bits, ptr + 10, 14),
    }
    ptr += 24
    # ---------------------------------------------------------
    # Previous LRBG (direction reference)
    # ---------------------------------------------------------
    data["NID_PRVLRBG"] = {
        "NID_C":  DHTB.get_bits(bits, ptr, 10),
        "NID_BG": DHTB.get_bits(bits, ptr + 10, 14),
    }
    ptr += 24
    # ---------------------------------------------------------
    # Position and uncertainty
    # ---------------------------------------------------------
    data.update({
        "D_LRBG":       DHTB.get_bits(bits, ptr, 15),
        "Q_DIRLRBG":    DHTB.get_bits(bits, ptr + 15, 2),
        "Q_DLRBG":      DHTB.get_bits(bits, ptr + 17, 2),
        "L_DOUBTOVER":  DHTB.get_bits(bits, ptr + 19, 15),
        "L_DOUBTUNDER": DHTB.get_bits(bits, ptr + 34, 15),
    })
    ptr += 49
    # ---------------------------------------------------------
    # Train length information
    # ---------------------------------------------------------
    data["Q_LENGTH"] = DHTB.get_bits(bits, ptr, 2)
    ptr += 2
    # Only if train integrity confirmed
    if data["Q_LENGTH"] in (1, 2):
        data["L_TRAININT"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15
    # ---------------------------------------------------------
    # Speed and running direction
    # ---------------------------------------------------------
    data.update({
        "V_TRAIN":    DHTB.get_bits(bits, ptr, 7),
        "Q_DIRTRAIN": DHTB.get_bits(bits, ptr + 7, 2),
    })
    ptr += 9
    # ---------------------------------------------------------
    # Mode and level
    # ---------------------------------------------------------
    data.update({
        "M_MODE":  DHTB.get_bits(bits, ptr, 4),
        "M_LEVEL": DHTB.get_bits(bits, ptr + 4, 3),
    })
    ptr += 7
    # ---------------------------------------------------------
    # Only if M_LEVEL = NTC
    # ---------------------------------------------------------
    if data["M_LEVEL"] == 1:  # NTC
        data["NID_NTC"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8
    return data

def decode_pt2(bits):
    """
    Packet 2 – Onboard supported system versions (Train to Track) Subset-026 §7.4.3.3
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "L_PACKET":   DHTB.get_bits(bits, 8, 13),
        "M_VERSION":  DHTB.get_bits(bits, 21, 7),
        "N_ITER":     DHTB.get_bits(bits, 28, 5),
        "VERSIONS": []
    }
    ptr = 33
    # ---------------------------------------------------------
    # Iterazioni M_VERSION(k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        version = {
            "M_VERSION_k": DHTB.get_bits(bits, ptr, 7)
        }
        ptr += 7
        data["VERSIONS"].append(version)
    return data

def decode_pt4(bits):
    """
    Packet 4 – Error reporting (Train to Track) Subset-026 §7.4.3.4
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "L_PACKET":   DHTB.get_bits(bits, 8, 13),
        "M_ERROR":    DHTB.get_bits(bits, 21, 8),
    }
    return data

def decode_pt5(bits):
    """
    Packet 5 – Train running number (Train to Track) Subset-026 §7.4.3.4.1
    """
    data = {
        "NID_PACKET":      DHTB.get_bits(bits, 0, 8),
        "L_PACKET":        DHTB.get_bits(bits, 8, 13),
        "NID_OPERATIONAL": DHTB.get_bits(bits, 21, 32),
    }
    return data


def decode_pt9(bits):
    """
    Packet 9 – Level 2/3 transition information (Train to Track) Subset-026 §7.4.3.4.2
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "L_PACKET":   DHTB.get_bits(bits, 8, 13),
        "NID_LTRBG": {
            "NID_C":  DHTB.get_bits(bits, 21, 10),
            "NID_BG": DHTB.get_bits(bits, 31, 14),
        }
    }
    return data

def decode_pt11(bits):
    """
    Packet 11 – Validated train data (Train to Track)
    Subset-026 §7.4.3.5
    Condizioni e iterazioni UNISIG rispettate alla lettera
    """

    data = {
        "NID_PACKET":      DHTB.get_bits(bits, 0, 8),
        "L_PACKET":        DHTB.get_bits(bits, 8, 13),
        "NC_CDTRAIN":      DHTB.get_bits(bits, 21, 4),
        "NC_TRAIN":        DHTB.get_bits(bits, 25, 15),
        "L_TRAIN":         DHTB.get_bits(bits, 40, 12),
        "V_MAXTRAIN":      DHTB.get_bits(bits, 52, 7),
        "M_LOADINGGAUGE":  DHTB.get_bits(bits, 59, 8),
        "M_AXLELOADCAT":   DHTB.get_bits(bits, 67, 7),
        "M_AIRTIGHT":      DHTB.get_bits(bits, 74, 2),
        "N_AXLE":          DHTB.get_bits(bits, 76, 10),
    }
    ptr = 86
    # ---------------------------------------------------------
    # Traction systems (first N_ITER)
    # ---------------------------------------------------------
    data["N_ITER_VOLTAGE"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5
    data["TRACTION_SYSTEMS"] = []

    for _ in range(data["N_ITER_VOLTAGE"]):
        section = {
            "M_VOLTAGE": DHTB.get_bits(bits, ptr, 4),
        }
        ptr += 4
        # Only if M_VOLTAGE != 0 → NID_CTRACTION
        if section["M_VOLTAGE"] != 0:
            section["NID_CTRACTION"] = DHTB.get_bits(bits, ptr, 10)
            ptr += 10
        data["TRACTION_SYSTEMS"].append(section)
    # ---------------------------------------------------------
    # National train control systems (second N_ITER)
    # ---------------------------------------------------------
    data["N_ITER_NTC"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5
    data["NATIONAL_SYSTEMS"] = []
    for _ in range(data["N_ITER_NTC"]):
        ntc = {
            "NID_NTC": DHTB.get_bits(bits, ptr, 8),
        }
        ptr += 8
        data["NATIONAL_SYSTEMS"].append(ntc)
    return data

def decode_pt44(bits):
    """
    Packet 44 – Data used by applications outside the ERTMS/ETCS system Train to Track Subset-026 §7.4.3.6
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "L_PACKET":   DHTB.get_bits(bits, 8, 13),
        "NID_XUSER":  DHTB.get_bits(bits, 21, 9),
    }
    ptr = 30
    # ---------------------------------------------------------
    # Remaining data: application specific (raw, not interpreted)
    # ---------------------------------------------------------
    remaining_length = data["L_PACKET"] - ptr
    if remaining_length > 0:
        data["XUSER_DATA"] = DHTB.get_bits(bits, ptr, remaining_length)
    return data












