"""Decodifica pacchetti Track to train (versione attuale del progetto)."""

import Decodifica_Hex_to_Bin as DHTB


def decode_p0(bits):
   """
    Packet 0 – Virtual balise cover Subset-026 §7.4.2.0
    """
   return {"NID_PACKET": 0, "NID_VBCMK": DHTB.get_bits(bits, 8, 6)}


def decode_p2(bits):
   """
    Packet 2 –  System Version order Subset-026 §7.4.2.1
    """
   return {
        "NID_PACKET": 2,
        "Q_DIR": DHTB.get_bits(bits, 8, 2),
        "L_PACKET": DHTB.get_bits(bits, 10, 13),
        "M_VERSION": DHTB.get_bits(bits, 23, 7),
    }

def decode_p3(bits):
    """
    Packet 3 – National Values Subset-026 §7.4.2.1.1
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "D_VALIDNV":  DHTB.get_bits(bits, 25, 15),
        "NID_C":      DHTB.get_bits(bits, 40, 10),
        "N_ITER":     DHTB.get_bits(bits, 50, 5),
        "ADDITIONAL_NATIONAL_AREAS": []
    }

    ptr = 55

    # ------------------------------------------------------------------
    # N_ITER → NID_C(k)
    # ------------------------------------------------------------------
    for _ in range(data["N_ITER"]):
        area = {
            "NID_C_k": DHTB.get_bits(bits, ptr, 10)
        }
        ptr += 10
        data["ADDITIONAL_NATIONAL_AREAS"].append(area)

    # ------------------------------------------------------------------
    # Valori nazionali (campi fissi)
    # ------------------------------------------------------------------
    data.update({
        "V_NVSHUNT":     DHTB.get_bits(bits, ptr, 7),
        "V_NVSTFF":      DHTB.get_bits(bits, ptr + 7, 7),
        "V_NVONSIGHT":   DHTB.get_bits(bits, ptr + 14, 7),
        "V_NVLIMSUPERV": DHTB.get_bits(bits, ptr + 21, 7),
        "V_NVUNFIT":     DHTB.get_bits(bits, ptr + 28, 7),
    })
    ptr += 35

    data.update({
        "V_NVREL":         DHTB.get_bits(bits, ptr, 7),
        "D_NVROLL":        DHTB.get_bits(bits, ptr + 7, 15),
        "Q_NVSBTSMPERM":   DHTB.get_bits(bits, ptr + 22, 1),
        "Q_NVE MRRLS":     DHTB.get_bits(bits, ptr + 23, 1),
        "Q_NVGUPERM":      DHTB.get_bits(bits, ptr + 24, 1),
        "Q_NVSBFBPERM":    DHTB.get_bits(bits, ptr + 25, 1),
        "Q_NVINS HICPERM": DHTB.get_bits(bits, ptr + 26, 1),
    })
    ptr += 27

    data.update({
        "V_NVALLOWOVTRP": DHTB.get_bits(bits, ptr, 7),
        "V_NVSUPOVTRP":   DHTB.get_bits(bits, ptr + 7, 7),
        "D_NVOVTRP":      DHTB.get_bits(bits, ptr + 14, 15),
        "T_NVOVTRP":      DHTB.get_bits(bits, ptr + 29, 8),
        "D_NVPOTRP":      DHTB.get_bits(bits, ptr + 37, 15),
        "M_NVCONTACT":    DHTB.get_bits(bits, ptr + 52, 2),
        "T_NVCONTACT":    DHTB.get_bits(bits, ptr + 54, 8),
        "M_NVDERUN":      DHTB.get_bits(bits, ptr + 62, 1),
        "D_NVSTFF":       DHTB.get_bits(bits, ptr + 63, 15),
    })
    ptr += 78

    data.update({
        "Q_NVDRIVER_ADHES": DHTB.get_bits(bits, ptr, 1),
        "A_NVMAXREDADH1":   DHTB.get_bits(bits, ptr + 1, 6),
        "A_NVMAXREDADH2":   DHTB.get_bits(bits, ptr + 7, 6),
        "A_NVMAXREDADH3":   DHTB.get_bits(bits, ptr + 13, 6),
        "Q_NVLOCACC":       DHTB.get_bits(bits, ptr + 19, 6),
        "M_NVAVADH":        DHTB.get_bits(bits, ptr + 25, 5),
        "M_NVEBCL":         DHTB.get_bits(bits, ptr + 30, 4),
        "Q_NVKINT":         DHTB.get_bits(bits, ptr + 34, 1),
    })
    ptr += 35

    # ------------------------------------------------------------------
    # CURVE NVK — solo se Q_NVKINT == 1
    # ------------------------------------------------------------------
    data["NVKINT_SECTIONS"] = []

    if data["Q_NVKINT"] == 1:
        n_iter = DHTB.get_bits(bits, ptr, 5)
        ptr += 5

        for _ in range(n_iter):
            section = {}

            section["Q_NVKINTSET"] = DHTB.get_bits(bits, ptr, 2)
            ptr += 2

            # ------------------------------
            # Q_NVKINTSET == 1 → A_NVP12 / A_NVP23
            # ------------------------------
            if section["Q_NVKINTSET"] == 1:
                section["A_NVP12"] = DHTB.get_bits(bits, ptr, 6)
                section["A_NVP23"] = DHTB.get_bits(bits, ptr + 6, 6)
                ptr += 12

            section["V_NVKINT"] = DHTB.get_bits(bits, ptr, 7)
            section["M_NVKINT"] = DHTB.get_bits(bits, ptr + 7, 7)
            ptr += 14

            # ------------------------------
            # N_ITER(k,m)
            # ------------------------------
            section["SUBSECTIONS"] = []
            n_iter_m = DHTB.get_bits(bits, ptr, 5)
            ptr += 5

            for _ in range(n_iter_m):
                sub = {
                    "V_NVKINT_m": DHTB.get_bits(bits, ptr, 7),
                    "M_NVKINT_m": DHTB.get_bits(bits, ptr + 7, 7)
                }
                ptr += 14
                section["SUBSECTIONS"].append(sub)

            data["NVKINT_SECTIONS"].append(section)

    # ------------------------------------------------------------------
    # NVKRINT (lunghezze)
    # ------------------------------------------------------------------
    data["L_NVKRINT"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5

    data["M_NVKRINT"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5

    # ------------------------------
    # N_ITER(L)
    # ------------------------------
    data["NVKRINT_SECTIONS"] = []
    n_iter_l = DHTB.get_bits(bits, ptr, 5)
    ptr += 5

    for _ in range(n_iter_l):
        section = {
            "L_NVKRINT_l": DHTB.get_bits(bits, ptr, 5),
            "M_NVKRINT_l": DHTB.get_bits(bits, ptr + 5, 5)
        }
        ptr += 10
        data["NVKRINT_SECTIONS"].append(section)

    return data


def decode_p5(bits):
    """
    Packet 5 – Linking Subset-026 §7.4.2.2
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "D_LINK":     DHTB.get_bits(bits, 25, 15),
        "Q_NEWCOUNTRY": DHTB.get_bits(bits, 40, 1),
    }

    ptr = 41

    # ---------------------------------------------------------
    # Q_NEWCOUNTRY == 1 → NID_C
    # ---------------------------------------------------------
    if data["Q_NEWCOUNTRY"] == 1:
        data["NID_C"] = DHTB.get_bits(bits, ptr, 10)
        ptr += 10

    # ---------------------------------------------------------
    # Campi base del Linking
    # ---------------------------------------------------------
    data.update({
        "NID_BG":           DHTB.get_bits(bits, ptr, 14),
        "Q_LINKORIENTATION":DHTB.get_bits(bits, ptr + 14, 1),
        "Q_LINKREACTION":   DHTB.get_bits(bits, ptr + 15, 2),
        "Q_LOCACC":         DHTB.get_bits(bits, ptr + 17, 6),
    })
    ptr += 23

    # ---------------------------------------------------------
    # Iterazioni successive (N_ITER)
    # ---------------------------------------------------------
    data["N_ITER"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5

    data["LINKING_SECTIONS"] = []

    for _ in range(data["N_ITER"]):
        section = {
            "D_LINK_k":      DHTB.get_bits(bits, ptr, 15),
            "Q_NEWCOUNTRY_k":DHTB.get_bits(bits, ptr + 15, 1),
        }
        ptr += 16

        # -----------------------------------------------------
        # Q_NEWCOUNTRY(k) == 1 → NID_C(k)
        # -----------------------------------------------------
        if section["Q_NEWCOUNTRY_k"] == 1:
            section["NID_C_k"] = DHTB.get_bits(bits, ptr, 10)
            ptr += 10

        section.update({
            "NID_BG_k":           DHTB.get_bits(bits, ptr, 14),
            "Q_LINKORIENTATION_k":DHTB.get_bits(bits, ptr + 14, 1),
            "Q_LINKREACTION_k":   DHTB.get_bits(bits, ptr + 15, 2),
            "Q_LOCACC_k":         DHTB.get_bits(bits, ptr + 17, 6),
        })
        ptr += 23

        data["LINKING_SECTIONS"].append(section)

    return data


def decode_p6(bits):
    """
    Packet 6 – Virtual Balise Cover order Subset-026 §7.4.2.2.1
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_VBCO":     DHTB.get_bits(bits, 23, 1),
        "NID_VBCMK":  DHTB.get_bits(bits, 24, 6),
        "NID_C":      DHTB.get_bits(bits, 30, 10),
    }

    ptr = 40

    # ---------------------------------------------------------
    # Only if Q_VBCO = 1 → T_VBC follows
    # ---------------------------------------------------------
    if data["Q_VBCO"] == 1:
        data["T_VBC"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8

    return data

def decode_p12(bits):
    """
    Packet 12 – Level 1 Movement Authority Subset-026 §7.4.2.3
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "V_MAIN":     DHTB.get_bits(bits, 25, 7),
        "V_EMA":      DHTB.get_bits(bits, 32, 7),
        "T_EMA":      DHTB.get_bits(bits, 39, 10),
        "N_ITER":     DHTB.get_bits(bits, 49, 5),
        "SECTIONS": []
    }

    ptr = 54

    # ---------------------------------------------------------
    # Iterazione sezioni MA (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "L_SECTION":      DHTB.get_bits(bits, ptr, 15),
            "Q_SECTIONTIMER": DHTB.get_bits(bits, ptr + 15, 1),
        }
        ptr += 16

        # -----------------------------
        # Only if Q_SECTIONTIMER(k) = 1
        # -----------------------------
        if section["Q_SECTIONTIMER"] == 1:
            section["T_SECTIONTIMER"] = DHTB.get_bits(bits, ptr, 10)
            section["D_SECTIONTIMERSTOPLOC"] = DHTB.get_bits(bits, ptr + 10, 15)
            ptr += 25

        data["SECTIONS"].append(section)

    # ---------------------------------------------------------
    # End of MA section
    # ---------------------------------------------------------
    data["L_ENDSECTION"] = DHTB.get_bits(bits, ptr, 15)
    data["Q_SECTIONTIMER_END"] = DHTB.get_bits(bits, ptr + 15, 1)
    ptr += 16

    # Only if Q_SECTIONTIMER = 1
    if data["Q_SECTIONTIMER_END"] == 1:
        data["T_SECTIONTIMER_END"] = DHTB.get_bits(bits, ptr, 10)
        data["D_SECTIONTIMERSTOPLOC_END"] = DHTB.get_bits(bits, ptr + 10, 15)
        ptr += 25

    # ---------------------------------------------------------
    # End Timer
    # ---------------------------------------------------------
    data["Q_ENDTIMER"] = DHTB.get_bits(bits, ptr, 1)
    ptr += 1

    if data["Q_ENDTIMER"] == 1:
        data["T_ENDTIMER"] = DHTB.get_bits(bits, ptr, 10)
        data["D_ENDTIMERSTARTLOC"] = DHTB.get_bits(bits, ptr + 10, 15)
        ptr += 25

    # ---------------------------------------------------------
    # Danger Point
    # ---------------------------------------------------------
    data["Q_DANGERPOINT"] = DHTB.get_bits(bits, ptr, 1)
    ptr += 1

    if data["Q_DANGERPOINT"] == 1:
        data["D_DP"] = DHTB.get_bits(bits, ptr, 15)
        data["V_RELEASEDP"] = DHTB.get_bits(bits, ptr + 15, 7)
        ptr += 22

    # ---------------------------------------------------------
    # Overlap
    # ---------------------------------------------------------
    data["Q_OVERLAP"] = DHTB.get_bits(bits, ptr, 1)
    ptr += 1

    if data["Q_OVERLAP"] == 1:
        data["D_STARTOL"] = DHTB.get_bits(bits, ptr, 15)
        data["T_OL"] = DHTB.get_bits(bits, ptr + 15, 10)
        data["D_OL"] = DHTB.get_bits(bits, ptr + 25, 15)
        data["V_RELEASEOL"] = DHTB.get_bits(bits, ptr + 40, 7)
        ptr += 47

    return data


def decode_p15(bits):
    """
    Packet 15 – Level 2/3 Movement Authority Subset-026 §7.4.2.4
    """
    # Campi base fissi
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "V_EMA":      DHTB.get_bits(bits, 25, 7),
        "T_EMA":      DHTB.get_bits(bits, 32, 10),
        "N_ITER":     DHTB.get_bits(bits, 42, 5),
        "SECTIONS":   []
    }

    ptr = 47

    # --- Iterazione Sezioni (k) -------------
    for _ in range(data["N_ITER"]):
        section = {
            "L_SECTION":      DHTB.get_bits(bits, ptr, 15),
            "Q_SECTIONTIMER": DHTB.get_bits(bits, ptr + 15, 1)
        }
        ptr += 16
        if section["Q_SECTIONTIMER"] == 1:
            section["T_SECTIONTIMER"]      = DHTB.get_bits(bits, ptr, 10)
            section["D_SECTIONTIMERSTOPLOC"] = DHTB.get_bits(bits, ptr + 10, 15)
            ptr += 25
        data["SECTIONS"].append(section)

    # --- Fine Sezione MA ---
    data["L_ENDSECTION"]  = DHTB.get_bits(bits, ptr, 15)
    data["Q_SECTIONTIMER"] = DHTB.get_bits(bits, ptr + 15, 1)
    ptr += 16

    if data["Q_SECTIONTIMER"] == 1:
        data["T_SECTIONTIMER"]      = DHTB.get_bits(bits, ptr, 10)
        data["D_SECTIONTIMERSTOPLOC"] = DHTB.get_bits(bits, ptr + 10, 15)
        ptr += 25

    # --- Danger Point ---
    data["Q_ENDTIMER"] = DHTB.get_bits(bits, ptr, 1)
    ptr += 1
    if data["Q_ENDTIMER"] == 1:
        data["T_ENDTIMER"]        = DHTB.get_bits(bits, ptr, 10)
        data["D_ENDTIMERSTARTLOC"] = DHTB.get_bits(bits, ptr + 10, 15)
        ptr += 25

    data["Q_DANGERPOINT"] = DHTB.get_bits(bits, ptr, 1)
    ptr += 1
    if data["Q_DANGERPOINT"] == 1:
        data["D_DP"]          = DHTB.get_bits(bits, ptr, 15)
        data["V_RELEASEDP"]   = DHTB.get_bits(bits, ptr + 15, 7)
        ptr += 22

    # --- Overlap ---
    data["Q_OVERLAP"] = DHTB.get_bits(bits, ptr, 1)
    ptr += 1
    if data["Q_OVERLAP"] == 1:
        data["D_STARTOL"]   = DHTB.get_bits(bits, ptr, 15)
        data["T_OL"]        = DHTB.get_bits(bits, ptr + 15, 10)
        data["D_OL"]        = DHTB.get_bits(bits, ptr + 25, 15)
        data["V_RELEASEOL"] = DHTB.get_bits(bits, ptr + 40, 7)
        ptr += 47

    return data

def decode_p13(bits):
    """
    Packet 13 – Staff Responsible distance information from loop Subset-026 §7.4.2.3.1
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "Q_NEWCOUNTRY_1": DHTB.get_bits(bits, 25, 1),
    }

    ptr = 26

    # ---------------------------------------------------------
    # Q_NEWCOUNTRY (1) → NID_C
    # ---------------------------------------------------------
    if data["Q_NEWCOUNTRY_1"] == 1:
        data["NID_C_1"] = DHTB.get_bits(bits, ptr, 10)
        ptr += 10

    # ---------------------------------------------------------
    # Main signal balise group
    # ---------------------------------------------------------
    data["NID_BG_1"] = DHTB.get_bits(bits, ptr, 14)
    ptr += 14

    # ---------------------------------------------------------
    # Second Q_NEWCOUNTRY
    # ---------------------------------------------------------
    data["Q_NEWCOUNTRY_2"] = DHTB.get_bits(bits, ptr, 1)
    ptr += 1

    # Q_NEWCOUNTRY (2) → NID_C
    if data["Q_NEWCOUNTRY_2"] == 1:
        data["NID_C_2"] = DHTB.get_bits(bits, ptr, 10)
        ptr += 10

    # ---------------------------------------------------------
    # Reference balise
    # ---------------------------------------------------------
    data["NID_BG_2"] = DHTB.get_bits(bits, ptr, 14)
    ptr += 14

    # ---------------------------------------------------------
    # Staff Responsible distance
    # ---------------------------------------------------------
    data["D_SR"] = DHTB.get_bits(bits, ptr, 15)
    ptr += 15

    # ---------------------------------------------------------
    # Iterazioni successive N_ITER
    # ---------------------------------------------------------
    data["N_ITER"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5

    data["SR_SECTIONS"] = []

    for _ in range(data["N_ITER"]):
        section = {
            "Q_NEWCOUNTRY_k": DHTB.get_bits(bits, ptr, 1),
        }
        ptr += 1

        # ---------------------------------------------
        # Q_NEWCOUNTRY(k) → NID_C(k)
        # ---------------------------------------------
        if section["Q_NEWCOUNTRY_k"] == 1:
            section["NID_C_k"] = DHTB.get_bits(bits, ptr, 10)
            ptr += 10

        section.update({
            "NID_BG_k": DHTB.get_bits(bits, ptr, 14),
        })
        ptr += 14

        section["D_SR_k"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15

        data["SR_SECTIONS"].append(section)

    return data




def decode_p16(bits):
    """
    Packet 16 – Repositioning Information Subset-026 §7.4.2.5
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "L_SECTION":  DHTB.get_bits(bits, 25, 15),
    }

    return data


def decode_p21(bits):
    """
    Packet 21 – Gradient Profile Subset-026 §7.4.2.6
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "D_GRADIENT": DHTB.get_bits(bits, 25, 15),
        "Q_GDIR":     DHTB.get_bits(bits, 40, 1),  # 0 = downhill, 1 = uphill
        "G_A":        DHTB.get_bits(bits, 41, 8),
        "N_ITER":     DHTB.get_bits(bits, 49, 5),
        "SECTIONS": []
    }

    ptr = 54

    # ---------------------------------------------------------
    # Iterazioni Gradient Profile (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "D_GRADIENT_k": DHTB.get_bits(bits, ptr, 15),
            "Q_GDIR_k":     DHTB.get_bits(bits, ptr + 15, 1),
            "G_A_k":        DHTB.get_bits(bits, ptr + 16, 8),
        }
        ptr += 24

        data["SECTIONS"].append(section)

    return data

def decode_p27(bits):
    """
    Packet 27 – International Static Speed Profile Subset-026 §7.4.2.7
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "D_STATIC":   DHTB.get_bits(bits, 25, 15),
        "V_STATIC":   DHTB.get_bits(bits, 40, 7),
        "Q_FRONT":    DHTB.get_bits(bits, 47, 1),
        "N_ITER":     DHTB.get_bits(bits, 48, 5),
        "SECTIONS": []
    }

    ptr = 53

    # ------------------------------------------------------------------
    # Sezione base – Q_DIFF
    # ------------------------------------------------------------------
    data["Q_DIFF"] = DHTB.get_bits(bits, ptr, 2)
    ptr += 2

    # Only if Q_DIFF = 0 → NC_CDDIFF follows
    if data["Q_DIFF"] == 0:
        data["NC_CDDIFF"] = DHTB.get_bits(bits, ptr, 4)
        ptr += 4

    # Only if Q_DIFF = 1 or 2 → NC_DIFF follows
    if data["Q_DIFF"] in (1, 2):
        data["NC_DIFF"] = DHTB.get_bits(bits, ptr, 4)
        ptr += 4

    data["V_DIFF"] = DHTB.get_bits(bits, ptr, 7)
    ptr += 7

    # ------------------------------------------------------------------
    # Iterazioni Static Speed Profile (k)
    # ------------------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "D_STATIC_k": DHTB.get_bits(bits, ptr, 15),
            "V_STATIC_k": DHTB.get_bits(bits, ptr + 15, 7),
            "Q_FRONT_k":  DHTB.get_bits(bits, ptr + 22, 1),
            "N_ITER_k":   DHTB.get_bits(bits, ptr + 23, 5),
            "SUBSECTIONS": []
        }
        ptr += 28

        # --------------------------------------------------------------
        # Iterazioni differenziali (k,m)
        # --------------------------------------------------------------
        for _ in range(section["N_ITER_k"]):
            sub = {
                "Q_DIFF_km": DHTB.get_bits(bits, ptr, 2),
            }
            ptr += 2

            # Only if Q_DIFF(k,m) = 0 → NC_CDDIFF(k,m)
            if sub["Q_DIFF_km"] == 0:
                sub["NC_CDDIFF_km"] = DHTB.get_bits(bits, ptr, 4)
                ptr += 4

            # Only if Q_DIFF(k,m) = 1 or 2 → NC_DIFF(k,m)
            if sub["Q_DIFF_km"] in (1, 2):
                sub["NC_DIFF_km"] = DHTB.get_bits(bits, ptr, 4)
                ptr += 4

            sub["V_DIFF_km"] = DHTB.get_bits(bits, ptr, 7)
            ptr += 7

            section["SUBSECTIONS"].append(sub)

        data["SECTIONS"].append(section)

    return data

def decode_p39(bits):
    """
    Packet 39 – Track Condition Change of traction system Subset-026 §7.4.2.8
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "D_TRACTION": DHTB.get_bits(bits, 25, 15),
        "M_VOLTAGE":  DHTB.get_bits(bits, 40, 4),
    }

    ptr = 44

    # ---------------------------------------------------------
    # Only if M_VOLTAGE != 0 → NID_CTRACTION
    # ---------------------------------------------------------
    if data["M_VOLTAGE"] != 0:
        data["NID_CTRACTION"] = DHTB.get_bits(bits, ptr, 10)
        ptr += 10

    return data

def decode_p40(bits):
    """
    Packet 40 – Track Condition Change of allowed current consumption Subset-026 §7.4.2.8.1
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "D_CURRENT":  DHTB.get_bits(bits, 25, 15),
        "M_CURRENT":  DHTB.get_bits(bits, 40, 10),
    }

    return data

def decode_p41(bits):
    """
    Packet 41 – Level Transition Order Subset-026 §7.4.2.9
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "D_LEVELTR":  DHTB.get_bits(bits, 25, 15),
        "M_LEVELTR":  DHTB.get_bits(bits, 40, 3),
    }

    ptr = 43

    # ---------------------------------------------------------
    # Only if M_LEVELTR = 1 (NTC) → NID_NTC
    # ---------------------------------------------------------
    if data["M_LEVELTR"] == 1:
        data["NID_NTC"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8

    # ---------------------------------------------------------
    # Acknowledge distance
    # ---------------------------------------------------------
    data["L_ACKLEVELTR"] = DHTB.get_bits(bits, ptr, 15)
    ptr += 15

    # ---------------------------------------------------------
    # Iterazioni successive N_ITER
    # ---------------------------------------------------------
    data["N_ITER"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5

    data["LEVEL_TRANSITIONS"] = []

    for _ in range(data["N_ITER"]):
        section = {
            "M_LEVELTR_k": DHTB.get_bits(bits, ptr, 3),
        }
        ptr += 3

        # Only if M_LEVELTR(k) = 1 (NTC)
        if section["M_LEVELTR_k"] == 1:
            section["NID_NTC_k"] = DHTB.get_bits(bits, ptr, 8)
            ptr += 8

        section["L_ACKLEVELTR_k"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15

        data["LEVEL_TRANSITIONS"].append(section)

    return data

def decode_p42(bits):
    """
    Packet 42 – Session Management Subset-026 §7.4.2.10
    """
    data = {
        "NID_PACKET":     DHTB.get_bits(bits, 0, 8),
        "Q_DIR":          DHTB.get_bits(bits, 8, 2),
        "L_PACKET":       DHTB.get_bits(bits, 10, 13),
        "Q_RBC":          DHTB.get_bits(bits, 23, 1),
        "NID_C":          DHTB.get_bits(bits, 24, 10),
        "NID_RBC":        DHTB.get_bits(bits, 34, 14),
        "NID_RADIO":      DHTB.get_bits(bits, 48, 64),
        "Q_SLEEPSESSION": DHTB.get_bits(bits, 112, 1),
    }

    return data


def decode_p44(bits):
    """
    Packet 44 – Data used by applications outside the ERTMS/ETCS system Subset-026 §7.4.2.11
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "NID_XUSER":  DHTB.get_bits(bits, 23, 9),
    }

    ptr = 32

    # ---------------------------------------------------------
    # Only if NID_XUSER == 102 → NID_NTC
    # (National System functions)
    # ---------------------------------------------------------
    if data["NID_XUSER"] == 102:
        data["NID_NTC"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8

    # ---------------------------------------------------------
    # Other data depending on NID_XUSER
    # Raw payload (not interpreted by UNISIG)
    # ---------------------------------------------------------
    remaining_length = data["L_PACKET"] - ptr
    if remaining_length > 0:
        data["XUSER_DATA"] = DHTB.get_bits(bits, ptr, remaining_length)

    return data


def decode_p45(bits):
    """
    Packet 45 – Radio Network registration
    Subset-026 §7.4.2.11.1
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "NID_MN":     DHTB.get_bits(bits, 23, 24),
    }

    return data

def decode_p46(bits):
    """
    Packet 46 – Conditional Level Transition Order Subset-026 §7.4.2.11.2
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "M_LEVELTR":  DHTB.get_bits(bits, 23, 3),
    }

    ptr = 26

    # ---------------------------------------------------------
    # Only if M_LEVELTR = 1 (NTC) → NID_NTC
    # ---------------------------------------------------------
    if data["M_LEVELTR"] == 1:
        data["NID_NTC"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8

    # ---------------------------------------------------------
    # Iterazioni successive
    # ---------------------------------------------------------
    data["N_ITER"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5

    data["LEVEL_TRANSITIONS"] = []

    for _ in range(data["N_ITER"]):
        section = {
            "M_LEVELTR_k": DHTB.get_bits(bits, ptr, 3),
        }
        ptr += 3

        # Only if M_LEVELTR(k) = 1 (NTC)
        if section["M_LEVELTR_k"] == 1:
            section["NID_NTC_k"] = DHTB.get_bits(bits, ptr, 8)
            ptr += 8

        data["LEVEL_TRANSITIONS"].append(section)

    return data

def decode_p49(bits):
    """
    Packet 49 – List of balises for SH Area Subset-026 §7.4.2.12
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "N_ITER":     DHTB.get_bits(bits, 23, 5),
        "BALISES": []
    }

    ptr = 28

    # ---------------------------------------------------------
    # Iterazioni balise (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "Q_NEWCOUNTRY_k": DHTB.get_bits(bits, ptr, 1),
        }
        ptr += 1

        # Only if Q_NEWCOUNTRY(k) = 1 → NID_C(k)
        if section["Q_NEWCOUNTRY_k"] == 1:
            section["NID_C_k"] = DHTB.get_bits(bits, ptr, 10)
            ptr += 10

        section["NID_BG_k"] = DHTB.get_bits(bits, ptr, 14)
        ptr += 14

        data["BALISES"].append(section)

    return data

def decode_p51(bits):
    """
    Packet 51 – Axle Load Speed Profile Subset-026 §7.4.2.13
    """

    data = {
        "NID_PACKET":  DHTB.get_bits(bits, 0, 8),
        "Q_DIR":       DHTB.get_bits(bits, 8, 2),
        "L_PACKET":    DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":     DHTB.get_bits(bits, 23, 2),
        "Q_TRACKINIT": DHTB.get_bits(bits, 25, 1),
    }

    ptr = 26

    # ---------------------------------------------------------
    # Track initial / common section
    # ---------------------------------------------------------
    if data["Q_TRACKINIT"] == 1:
        data["D_TRACKINIT"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15
    else:
        data["D_AXLELOAD"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15

    data.update({
        "L_AXLELOAD": DHTB.get_bits(bits, ptr, 15),
        "Q_FRONT":    DHTB.get_bits(bits, ptr + 15, 1),
        "N_ITER":     DHTB.get_bits(bits, ptr + 16, 5),
        "AXLELOAD_SECTIONS": []
    })
    ptr += 21

    # ---------------------------------------------------------
    # Axle load categories (n)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "M_AXLELOADCAT_n": DHTB.get_bits(bits, ptr, 7),
            "V_AXLELOAD_n":    DHTB.get_bits(bits, ptr + 7, 7)
        }
        ptr += 14
        data["AXLELOAD_SECTIONS"].append(section)

    # ---------------------------------------------------------
    # Additional Axle Load sections (k)
    # ---------------------------------------------------------
    data["N_ITER_K"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5

    data["AXLELOAD_DIST_SECTIONS"] = []

    for _ in range(data["N_ITER_K"]):
        k_section = {
            "D_AXLELOAD_k": DHTB.get_bits(bits, ptr, 15),
            "L_AXLELOAD_k": DHTB.get_bits(bits, ptr + 15, 15),
            "Q_FRONT_k":    DHTB.get_bits(bits, ptr + 30, 1),
            "N_ITER_k":     DHTB.get_bits(bits, ptr + 31, 5),
            "CATEGORIES": []
        }
        ptr += 36

        # ---------------------------------------------
        # Axle load categories inside section (k,m)
        # ---------------------------------------------
        for _ in range(k_section["N_ITER_k"]):
            sub = {
                "M_AXLELOADCAT_km": DHTB.get_bits(bits, ptr, 7),
                "V_AXLELOAD_km":    DHTB.get_bits(bits, ptr + 7, 7),
            }
            ptr += 14
            k_section["CATEGORIES"].append(sub)

        data["AXLELOAD_DIST_SECTIONS"].append(k_section)

    return data


def decode_p52(bits):
    """
    Packet 52 – Permitted Braking Distance Information Subset-026 §7.4.2.13.1
    """

    data = {
        "NID_PACKET":  DHTB.get_bits(bits, 0, 8),
        "Q_DIR":       DHTB.get_bits(bits, 8, 2),
        "L_PACKET":    DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":     DHTB.get_bits(bits, 23, 2),
        "Q_TRACKINIT": DHTB.get_bits(bits, 25, 1),
    }

    ptr = 26

    # ---------------------------------------------------------
    # Track initial / first braking distance
    # ---------------------------------------------------------
    if data["Q_TRACKINIT"] == 1:
        data["D_TRACKINIT"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15
    else:
        data["D_PBD"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15

    # ---------------------------------------------------------
    # Common PBD parameters
    # ---------------------------------------------------------
    data.update({
        "Q_GDIR":   DHTB.get_bits(bits, ptr, 1),
        "G_PBDSR":  DHTB.get_bits(bits, ptr + 1, 8),
        "Q_PBDSR":  DHTB.get_bits(bits, ptr + 9, 1),
        "D_PBDSR":  DHTB.get_bits(bits, ptr + 10, 15),
        "L_PBDSR":  DHTB.get_bits(bits, ptr + 25, 15),
        "N_ITER":   DHTB.get_bits(bits, ptr + 40, 5),
        "PBD_SECTIONS": []
    })

    ptr += 45

    # ---------------------------------------------------------
    # Iterazioni PBD (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "D_PBD_k":   DHTB.get_bits(bits, ptr, 15),
            "Q_GDIR_k":  DHTB.get_bits(bits, ptr + 15, 1),
            "G_PBDSR_k": DHTB.get_bits(bits, ptr + 16, 8),
            "Q_PBDSR_k": DHTB.get_bits(bits, ptr + 24, 1),
            "L_PBDSR_k": DHTB.get_bits(bits, ptr + 25, 15),
        }
        ptr += 40

        data["PBD_SECTIONS"].append(section)

    return data

def decode_p57(bits):
    """
    Packet 57 – Movement Authority Request Parameters Subset-026 §7.4.2.14
    """

    data = {
        "NID_PACKET":    DHTB.get_bits(bits, 0, 8),
        "Q_DIR":         DHTB.get_bits(bits, 8, 2),
        "L_PACKET":     DHTB.get_bits(bits, 10, 13),
        "T_MAR":         DHTB.get_bits(bits, 23, 8),
        "T_TIMEOUTRQST": DHTB.get_bits(bits, 31, 10),
        "T_CYCORQST":    DHTB.get_bits(bits, 41, 8),
    }

    return data

def decode_p58(bits):
    """
    Packet 58 – Position Report Parameters
    Subset-026 §7.4.2.15
    Condizioni UNISIG e iterazioni rispettate alla lettera
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "T_CYCLOC":   DHTB.get_bits(bits, 25, 8),
        "D_CYCLOC":   DHTB.get_bits(bits, 33, 15),
        "M_LOC":      DHTB.get_bits(bits, 48, 3),
        "N_ITER":     DHTB.get_bits(bits, 51, 5),
        "LOC_SECTIONS": []
    }

    ptr = 56

    # ---------------------------------------------------------
    # Iterazioni Localisation (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "D_LOC_k":    DHTB.get_bits(bits, ptr, 15),
            "Q_LGTLOC_k": DHTB.get_bits(bits, ptr + 15, 1),
        }
        ptr += 16

        data["LOC_SECTIONS"].append(section)

    return data

def decode_p63(bits):
    """
    Packet 63 – List of Balises in SR Authority Subset-026 §7.4.2.16
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "N_ITER":     DHTB.get_bits(bits, 23, 5),
        "BALISES": []
    }

    ptr = 28

    for _ in range(data["N_ITER"]):
        section = {
            "Q_NEWCOUNTRY_k": DHTB.get_bits(bits, ptr, 1),
        }
        ptr += 1

        # Only if Q_NEWCOUNTRY(k) = 1 → NID_C(k)
        if section["Q_NEWCOUNTRY_k"] == 1:
            section["NID_C_k"] = DHTB.get_bits(bits, ptr, 10)
            ptr += 10

        section["NID_BG_k"] = DHTB.get_bits(bits, ptr, 14)
        ptr += 14

        data["BALISES"].append(section)

    return data

def decode_p64(bits):
    """
    Packet 64 – Inhibition of revocable TSRs from balises in L2/3 Subset-026 §7.4.2.16.1
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
    }

    return data

def decode_p65(bits):
    """
    Packet 65 – Temporary Speed Restriction Subset-026 §7.4.2.17
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "NID_TSR":    DHTB.get_bits(bits, 25, 8),
        "D_TSR":      DHTB.get_bits(bits, 33, 15),
        "L_TSR":      DHTB.get_bits(bits, 48, 15),
        "Q_FRONT":    DHTB.get_bits(bits, 63, 1),
        "V_TSR":      DHTB.get_bits(bits, 64, 7),
    }

    return data

def decode_p66(bits):
    """
    Packet 66 – Temporary Speed Restriction Revocation Subset-026 §7.4.2.18
    """

    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "NID_TSR":    DHTB.get_bits(bits, 23, 8),
    }

    return data

def decode_p67(bits):
    """
    Packet 67 – Track Condition Big Metal Masses Subset-026 §7.4.2.19
    """

    data = {
        "NID_PACKET":  DHTB.get_bits(bits, 0, 8),
        "Q_DIR":       DHTB.get_bits(bits, 8, 2),
        "L_PACKET":    DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":     DHTB.get_bits(bits, 23, 2),
        "D_TRACKCOND": DHTB.get_bits(bits, 25, 15),
        "L_TRACKCOND": DHTB.get_bits(bits, 40, 15),
        "N_ITER":      DHTB.get_bits(bits, 55, 5),
        "SECTIONS": []
    }

    ptr = 60

    # ---------------------------------------------------------
    # Iterazioni Big Metal Masses (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "D_TRACKCOND_k": DHTB.get_bits(bits, ptr, 15),
            "L_TRACKCOND_k": DHTB.get_bits(bits, ptr + 15, 15),
        }
        ptr += 30

        data["SECTIONS"].append(section)

    return data

def decode_p68(bits):
    """
    Packet 68 – Track Condition Subset-026 §7.4.2.20
    """

    data = {
        "NID_PACKET":  DHTB.get_bits(bits, 0, 8),
        "Q_DIR":       DHTB.get_bits(bits, 8, 2),
        "L_PACKET":    DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":     DHTB.get_bits(bits, 23, 2),
        "Q_TRACKINIT": DHTB.get_bits(bits, 25, 1),
    }

    ptr = 26

    # ---------------------------------------------------------
    # Track initial / first track condition section
    # ---------------------------------------------------------
    if data["Q_TRACKINIT"] == 1:
        data["D_TRACKINIT"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15
    else:
        data["D_TRACKCOND"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15

    data.update({
        "L_TRACKCOND": DHTB.get_bits(bits, ptr, 15),
        "M_TRACKCOND": DHTB.get_bits(bits, ptr + 15, 4),
        "N_ITER":      DHTB.get_bits(bits, ptr + 19, 5),
        "TRACKCOND_SECTIONS": []
    })

    ptr += 24

    # ---------------------------------------------------------
    # Iterazioni Track Condition (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "D_TRACKCOND_k": DHTB.get_bits(bits, ptr, 15),
            "L_TRACKCOND_k": DHTB.get_bits(bits, ptr + 15, 15),
            "M_TRACKCOND_k": DHTB.get_bits(bits, ptr + 30, 4),
        }
        ptr += 34

        data["TRACKCOND_SECTIONS"].append(section)

    return data

def decode_p69(bits):
    """
    Packet 69 – Track Condition: Station Platforms Subset-026 §7.4.2.20.1
    """

    data = {
        "NID_PACKET":  DHTB.get_bits(bits, 0, 8),
        "Q_DIR":       DHTB.get_bits(bits, 8, 2),
        "L_PACKET":    DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":     DHTB.get_bits(bits, 23, 2),
        "Q_TRACKINIT": DHTB.get_bits(bits, 25, 1),
    }

    ptr = 26

    # ---------------------------------------------------------
    # Track initial / first platform section
    # ---------------------------------------------------------
    if data["Q_TRACKINIT"] == 1:
        data["D_TRACKINIT"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15
    else:
        data["D_TRACKCOND"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15

    data.update({
        "L_TRACKCOND": DHTB.get_bits(bits, ptr, 15),
        "M_PLATFORM":  DHTB.get_bits(bits, ptr + 15, 4),
        "Q_PLATFORM":  DHTB.get_bits(bits, ptr + 19, 2),
        "N_ITER":      DHTB.get_bits(bits, ptr + 21, 5),
        "PLATFORM_SECTIONS": []
    })
    ptr += 26
    # ---------------------------------------------------------
    # Iterazioni Station Platform (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "D_TRACKCOND_k": DHTB.get_bits(bits, ptr, 15),
            "L_TRACKCOND_k": DHTB.get_bits(bits, ptr + 15, 15),
            "M_PLATFORM_k":  DHTB.get_bits(bits, ptr + 30, 4),
            "Q_PLATFORM_k":  DHTB.get_bits(bits, ptr + 34, 2),
        }
        ptr += 36
        data["PLATFORM_SECTIONS"].append(section)
    return data

def decode_p70(bits):
    """
    Packet 70 – Route Suitability Data Subset-026 §7.4.2.21
    """

    data = {
        "NID_PACKET":  DHTB.get_bits(bits, 0, 8),
        "Q_DIR":       DHTB.get_bits(bits, 8, 2),
        "L_PACKET":    DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":     DHTB.get_bits(bits, 23, 2),
        "Q_TRACKINIT": DHTB.get_bits(bits, 25, 1),
    }

    ptr = 26

    # ---------------------------------------------------------
    # Track initial / first suitability section
    # ---------------------------------------------------------
    if data["Q_TRACKINIT"] == 1:
        data["D_TRACKINIT"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15
    else:
        data["D_SUITABILITY"] = DHTB.get_bits(bits, ptr, 15)
        ptr += 15

    # ---------------------------------------------------------
    # Suitability type
    # ---------------------------------------------------------
    data["Q_SUITABILITY"] = DHTB.get_bits(bits, ptr, 2)
    ptr += 2

    # ---------------------------------------------------------
    # Suitability parameters (base)
    # ---------------------------------------------------------
    if data["Q_SUITABILITY"] == 0:  # loading gauge
        data["M_LINEGAUGE"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8

    elif data["Q_SUITABILITY"] == 1:  # max axle load
        data["M_AXLELOADCAT"] = DHTB.get_bits(bits, ptr, 7)
        ptr += 7

    elif data["Q_SUITABILITY"] == 2:  # traction system
        data["M_VOLTAGE"] = DHTB.get_bits(bits, ptr, 4)
        ptr += 4
        if data["M_VOLTAGE"] != 0:
            data["NID_CTRACTION"] = DHTB.get_bits(bits, ptr, 10)
            ptr += 10
    # ---------------------------------------------------------
    # Iterazioni successive
    # ---------------------------------------------------------
    data["N_ITER"] = DHTB.get_bits(bits, ptr, 5)
    ptr += 5
    data["SUITABILITY_SECTIONS"] = []
    for _ in range(data["N_ITER"]):
        section = {
            "D_SUITABILITY_k": DHTB.get_bits(bits, ptr, 15),
            "Q_SUITABILITY_k": DHTB.get_bits(bits, ptr + 15, 2),
        }
        ptr += 17
        # ---------------------------------------------
        # Suitability parameters (k)
        # ---------------------------------------------
        if section["Q_SUITABILITY_k"] == 0:  # loading gauge
            section["M_LINEGAUGE_k"] = DHTB.get_bits(bits, ptr, 8)
            ptr += 8
        elif section["Q_SUITABILITY_k"] == 1:  # max axle load
            section["M_AXLELOADCAT_k"] = DHTB.get_bits(bits, ptr, 7)
            ptr += 7
        elif section["Q_SUITABILITY_k"] == 2:  # traction system
            section["M_VOLTAGE_k"] = DHTB.get_bits(bits, ptr, 4)
            ptr += 4
            if section["M_VOLTAGE_k"] != 0:
                section["NID_CTRACTION_k"] = DHTB.get_bits(bits, ptr, 10)
                ptr += 10
        data["SUITABILITY_SECTIONS"].append(section)
    return data

def decode_p71(bits):
    """
    Packet 71 – Adhesion factor Subset-026 §7.4.2.22
    """
    data = {
        "NID_PACKET":  DHTB.get_bits(bits, 0, 8),
        "Q_DIR":       DHTB.get_bits(bits, 8, 2),
        "L_PACKET":    DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":     DHTB.get_bits(bits, 23, 2),
        "D_ADHESION":  DHTB.get_bits(bits, 25, 15),
        "L_ADHESION":  DHTB.get_bits(bits, 40, 15),
        "M_ADHESION":  DHTB.get_bits(bits, 55, 1),
    }
    return data

def decode_p72(bits):
    """
    Packet 72 – Packet for sending plain text messages Subset-026 §7.4.2.23
    """

    data = {
        "NID_PACKET":   DHTB.get_bits(bits, 0, 8),
        "Q_DIR":        DHTB.get_bits(bits, 8, 2),
        "L_PACKET":     DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":      DHTB.get_bits(bits, 23, 2),
        "Q_TEXTCLASS":  DHTB.get_bits(bits, 25, 2),
        "Q_TEXTDISPLAY":DHTB.get_bits(bits, 27, 1),
    }

    ptr = 28

    # ---------------------------------------------------------
    # Start event
    # ---------------------------------------------------------
    data.update({
        "D_TEXTDISPLAY_START":      DHTB.get_bits(bits, ptr, 15),
        "M_MODETEXTDISPLAY_START": DHTB.get_bits(bits, ptr + 15, 4),
        "M_LEVELTEXTDISPLAY_START":DHTB.get_bits(bits, ptr + 19, 3),
    })
    ptr += 22

    if data["M_LEVELTEXTDISPLAY_START"] == 1:
        data["NID_NTC_START"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8

    # ---------------------------------------------------------
    # End event
    # ---------------------------------------------------------
    data.update({
        "L_TEXTDISPLAY_END":        DHTB.get_bits(bits, ptr, 15),
        "T_TEXTDISPLAY_END":        DHTB.get_bits(bits, ptr + 15, 10),
        "M_MODETEXTDISPLAY_END":   DHTB.get_bits(bits, ptr + 25, 4),
        "M_LEVELTEXTDISPLAY_END":  DHTB.get_bits(bits, ptr + 29, 3),
    })
    ptr += 32

    if data["M_LEVELTEXTDISPLAY_END"] == 1:
        data["NID_NTC_END"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8

    # ---------------------------------------------------------
    # Text confirmation handling
    # ---------------------------------------------------------
    data["Q_TEXTCONFIRM"] = DHTB.get_bits(bits, ptr, 2)
    ptr += 2

    if data["Q_TEXTCONFIRM"] != 0:
        data["Q_CONFETEXTDISPLAY"] = DHTB.get_bits(bits, ptr, 1)
        data["Q_TEXTREPORT"] = DHTB.get_bits(bits, ptr + 1, 1)
        ptr += 2

        if data["Q_TEXTREPORT"] == 1:
            data["NID_TEXTMESSAGE"] = DHTB.get_bits(bits, ptr, 8)
            data["NID_C"] = DHTB.get_bits(bits, ptr + 8, 10)
            data["NID_RBC"] = DHTB.get_bits(bits, ptr + 18, 14)
            ptr += 32

    # ---------------------------------------------------------
    # Text payload
    # ---------------------------------------------------------
    data["L_TEXT"] = DHTB.get_bits(bits, ptr, 8)
    ptr += 8

    # X_TEXT is L_TEXT bytes → L_TEXT * 8 bits
    text_bits_len = data["L_TEXT"] * 8
    data["X_TEXT"] = DHTB.get_bits(bits, ptr, text_bits_len)
    ptr += text_bits_len

    return data

def decode_p76(bits):
    """
    Packet 76 – Packet for sending fixed text messages
    Subset-026 §7.4.2.24
    Condizioni UNISIG rispettate alla lettera
    """

    data = {
        "NID_PACKET":    DHTB.get_bits(bits, 0, 8),
        "Q_DIR":         DHTB.get_bits(bits, 8, 2),
        "L_PACKET":      DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":       DHTB.get_bits(bits, 23, 2),
        "Q_TEXTCLASS":   DHTB.get_bits(bits, 25, 2),
        "Q_TEXTDISPLAY": DHTB.get_bits(bits, 27, 1),
    }

    ptr = 28

    # ---------------------------------------------------------
    # Start event
    # ---------------------------------------------------------
    data.update({
        "D_TEXTDISPLAY_START":       DHTB.get_bits(bits, ptr, 15),
        "M_MODETEXTDISPLAY_START":  DHTB.get_bits(bits, ptr + 15, 4),
        "M_LEVELTEXTDISPLAY_START": DHTB.get_bits(bits, ptr + 19, 3),
    })
    ptr += 22

    if data["M_LEVELTEXTDISPLAY_START"] == 1:
        data["NID_NTC_START"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8

    # ---------------------------------------------------------
    # End event
    # ---------------------------------------------------------
    data.update({
        "L_TEXTDISPLAY_END":         DHTB.get_bits(bits, ptr, 15),
        "T_TEXTDISPLAY_END":         DHTB.get_bits(bits, ptr + 15, 10),
        "M_MODETEXTDISPLAY_END":    DHTB.get_bits(bits, ptr + 25, 4),
        "M_LEVELTEXTDISPLAY_END":   DHTB.get_bits(bits, ptr + 29, 3),
    })
    ptr += 32
    if data["M_LEVELTEXTDISPLAY_END"] == 1:
        data["NID_NTC_END"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8
    # ---------------------------------------------------------
    # Text confirmation handling
    # ---------------------------------------------------------
    data["Q_TEXTCONFIRM"] = DHTB.get_bits(bits, ptr, 2)
    ptr += 2
    if data["Q_TEXTCONFIRM"] != 0:
        data["Q_CONFETEXTDISPLAY"] = DHTB.get_bits(bits, ptr, 1)
        data["Q_TEXTREPORT"] = DHTB.get_bits(bits, ptr + 1, 1)
        ptr += 2
        if data["Q_TEXTREPORT"] == 1:
            data["NID_TEXTMESSAGE"] = DHTB.get_bits(bits, ptr, 8)
            data["NID_C"] = DHTB.get_bits(bits, ptr + 8, 10)
            data["NID_RBC"] = DHTB.get_bits(bits, ptr + 18, 14)
            ptr += 32
    # ---------------------------------------------------------
    # Fixed text code
    # ---------------------------------------------------------
    data["Q_TEXT"] = DHTB.get_bits(bits, ptr, 8)
    ptr += 8
    return data

def decode_p79(bits):
    """
    Packet 79 – Geographical Position Information Subset-026 §7.4.2.25
    """

    data = {
        "NID_PACKET":    DHTB.get_bits(bits, 0, 8),
        "Q_DIR":         DHTB.get_bits(bits, 8, 2),
        "L_PACKET":      DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":       DHTB.get_bits(bits, 23, 2),
        "Q_NEWCOUNTRY":  DHTB.get_bits(bits, 25, 1),
    }
    ptr = 26
    # ---------------------------------------------------------
    # First reference (base)
    # ---------------------------------------------------------
    if data["Q_NEWCOUNTRY"] == 1:
        data["NID_C"] = DHTB.get_bits(bits, ptr, 10)
        ptr += 10
    data.update({
        "NID_BG":     DHTB.get_bits(bits, ptr, 14),
        "D_POSOFF":   DHTB.get_bits(bits, ptr + 14, 15),
        "Q_MPOSITION":DHTB.get_bits(bits, ptr + 29, 1),
        "M_POSITION": DHTB.get_bits(bits, ptr + 30, 24),
        "N_ITER":     DHTB.get_bits(bits, ptr + 54, 5),
        "POSITIONS": []
    })
    ptr += 59
    # ---------------------------------------------------------
    # Iterazioni Geographical Position (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "Q_NEWCOUNTRY_k": DHTB.get_bits(bits, ptr, 1),
        }
        ptr += 1
        if section["Q_NEWCOUNTRY_k"] == 1:
            section["NID_C_k"] = DHTB.get_bits(bits, ptr, 10)
            ptr += 10
        section.update({
            "NID_BG_k":      DHTB.get_bits(bits, ptr, 14),
            "D_POSOFF_k":    DHTB.get_bits(bits, ptr + 14, 15),
            "Q_MPOSITION_k": DHTB.get_bits(bits, ptr + 29, 1),
            "M_POSITION_k":  DHTB.get_bits(bits, ptr + 30, 24),
        })
        ptr += 54
        data["POSITIONS"].append(section)
    return data

def decode_p80(bits):
    """
    Packet 80 – Mode Profile Subset-026 §7.4.2.26
    """
    data = {
        "NID_PACKET":  DHTB.get_bits(bits, 0, 8),
        "Q_DIR":       DHTB.get_bits(bits, 8, 2),
        "L_PACKET":    DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":     DHTB.get_bits(bits, 23, 2),
        "D_MAMODE":    DHTB.get_bits(bits, 25, 15),
        "M_MAMODE":    DHTB.get_bits(bits, 40, 2),
        "V_MAMODE":    DHTB.get_bits(bits, 42, 7),
        "L_MAMODE":    DHTB.get_bits(bits, 49, 15),
        "L_ACKMAMODE": DHTB.get_bits(bits, 64, 15),
        "Q_MAMODE":    DHTB.get_bits(bits, 79, 1),
        "N_ITER":      DHTB.get_bits(bits, 80, 5),
        "MODE_SECTIONS": []
       }
    
    ptr = 85
    # ---------------------------------------------------------
    # Iterazioni Mode Profile (k)
    # ---------------------------------------------------------
    for _ in range(data["N_ITER"]):
        section = {
            "D_MAMODE_k":    DHTB.get_bits(bits, ptr, 15),
            "M_MAMODE_k":    DHTB.get_bits(bits, ptr + 15, 2),
            "V_MAMODE_k":    DHTB.get_bits(bits, ptr + 17, 7),
            "L_MAMODE_k":    DHTB.get_bits(bits, ptr + 24, 15),
            "L_ACKMAMODE_k": DHTB.get_bits(bits, ptr + 39, 15),
            "Q_MAMODE_k":    DHTB.get_bits(bits, ptr + 54, 1),
        }
        ptr += 55
        data["MODE_SECTIONS"].append(section)
    return data

def decode_p88(bits):
    """
    Packet 88 – Level Crossing information Subset-026 §7.4.2.26.1
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "NID_LX":     DHTB.get_bits(bits, 25, 8),
        "D_LX":       DHTB.get_bits(bits, 33, 15),
        "L_LX":       DHTB.get_bits(bits, 48, 15),
        "Q_LXSTATUS": DHTB.get_bits(bits, 63, 1),
    }
    ptr = 64
    # ---------------------------------------------------------
    # Only if Q_LXSTATUS = 1
    # ---------------------------------------------------------
    if data["Q_LXSTATUS"] == 1:
        data["V_LX"] = DHTB.get_bits(bits, ptr, 7)
        ptr += 7
        data["Q_STOPLX"] = DHTB.get_bits(bits, ptr, 1)
        ptr += 1
        # Only if Q_STOPLX = 1
        if data["Q_STOPLX"] == 1:
            data["L_STOPLX"] = DHTB.get_bits(bits, ptr, 15)
            ptr += 15
    return data

def decode_p90(bits):
    """
    Packet 90 – Track Ahead Free up to level 2/3 transition location Subset-026 §7.4.2.26.2
    """
    data = {
        "NID_PACKET":    DHTB.get_bits(bits, 0, 8),
        "Q_DIR":         DHTB.get_bits(bits, 8, 2),
        "L_PACKET":      DHTB.get_bits(bits, 10, 13),
        "Q_NEWCOUNTRY":  DHTB.get_bits(bits, 23, 1),
    }
    ptr = 24
    # ---------------------------------------------------------
    # Only if Q_NEWCOUNTRY = 1 → NID_C
    # ---------------------------------------------------------
    if data["Q_NEWCOUNTRY"] == 1:
        data["NID_C"] = DHTB.get_bits(bits, ptr, 10)
        ptr += 10
    data["NID_BG"] = DHTB.get_bits(bits, ptr, 14)
    ptr += 14
    return data

def decode_p131(bits):
    """
    Packet 131 – RBC transition order Subset-026 §7.4.2.27
    """
    data = {
        "NID_PACKET":     DHTB.get_bits(bits, 0, 8),
        "Q_DIR":          DHTB.get_bits(bits, 8, 2),
        "L_PACKET":       DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":        DHTB.get_bits(bits, 23, 2),
        "D_RBCTR":        DHTB.get_bits(bits, 25, 15),
        "NID_C":          DHTB.get_bits(bits, 40, 10),
        "NID_RBC":        DHTB.get_bits(bits, 50, 14),
        "NID_RADIO":      DHTB.get_bits(bits, 64, 64),
        "Q_SLEEPSESSION": DHTB.get_bits(bits, 128, 1),
    }
    return data
def decode_p132(bits):
    """
    Packet 132 – Danger for Shunting information Subset-026 §7.4.2.28
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_ASPECT":   DHTB.get_bits(bits, 23, 1),
    }
    return data

def decode_p133(bits):
    """
    Packet 133 – Radio infill area information Subset-026 §7.4.2.29
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "Q_RIU":      DHTB.get_bits(bits, 25, 1),
        "NID_C_RIU":  DHTB.get_bits(bits, 26, 10),
        "NID_RIU":    DHTB.get_bits(bits, 36, 14),
        "NID_RADIO":  DHTB.get_bits(bits, 50, 64),
        "D_INFILL":   DHTB.get_bits(bits, 114, 15),
        "NID_C":      DHTB.get_bits(bits, 129, 10),
        "NID_BG":     DHTB.get_bits(bits, 139, 14),
    }
    return data


def decode_p134(bits):
    """
    Packet 134 – EOLM Packet Subset-026 §7.4.2.30
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "NID_LOOP":   DHTB.get_bits(bits, 25, 14),
        "D_LOOP":     DHTB.get_bits(bits, 39, 15),
        "L_LOOP":     DHTB.get_bits(bits, 54, 15),
        "Q_LOOPDIR":  DHTB.get_bits(bits, 69, 1),
        "Q_SSCODE":   DHTB.get_bits(bits, 70, 4),
    }
    return data

def decode_p135(bits):
    """
    Packet 135 – Stop Shunting on desk opening Subset-026 §7.4.2.31
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
    }
    return data

def decode_p136(bits):
    """
    Packet 136 – Infill location reference Subset-026 §7.4.2.32
    """
    data = {
        "NID_PACKET":   DHTB.get_bits(bits, 0, 8),
        "Q_DIR":        DHTB.get_bits(bits, 8, 2),
        "L_PACKET":     DHTB.get_bits(bits, 10, 13),
        "Q_NEWCOUNTRY": DHTB.get_bits(bits, 23, 1),
    }
    ptr = 24
    # ---------------------------------------------------------
    # Only if Q_NEWCOUNTRY = 1 → NID_C
    # ---------------------------------------------------------
    if data["Q_NEWCOUNTRY"] == 1:
        data["NID_C"] = DHTB.get_bits(bits, ptr, 10)
        ptr += 10
    data["NID_BG"] = DHTB.get_bits(bits, ptr, 14)
    ptr += 14
    return data

def decode_p137(bits):
    """
    Packet 137 – Stop if in Staff Responsible Subset-026 §7.4.2.33
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SRSTOP":   DHTB.get_bits(bits, 23, 1),
    }
    return data

def decode_p138(bits):
    """
    Packet 138 – Reversing area information Subset-026 §7.4.2.34
    """
    data = {
        "NID_PACKET":     DHTB.get_bits(bits, 0, 8),
        "Q_DIR":          DHTB.get_bits(bits, 8, 2),
        "L_PACKET":       DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":        DHTB.get_bits(bits, 23, 2),
        "D_STARTREVERSE": DHTB.get_bits(bits, 25, 15),
        "L_REVERSEAREA":  DHTB.get_bits(bits, 40, 15),
    }
    return data


def decode_p139(bits):
    """
    Packet 139 – Reversing supervision information Subset-026 §7.4.2.35
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_SCALE":    DHTB.get_bits(bits, 23, 2),
        "D_REVERSE":  DHTB.get_bits(bits, 25, 15),
        "V_REVERSE":  DHTB.get_bits(bits, 40, 7),
    }
    return data

def decode_p140(bits):
    """
    Packet 140 – Train running number from RBC Subset-026 §7.4.2.36
    """
    data = {
        "NID_PACKET":       DHTB.get_bits(bits, 0, 8),
        "Q_DIR":            DHTB.get_bits(bits, 8, 2),
        "L_PACKET":         DHTB.get_bits(bits, 10, 13),
        "NID_OPERATIONAL":  DHTB.get_bits(bits, 23, 32),
    }
    return data

def decode_p141(bits):
    """
    Packet 141 – Default Gradient for Temporary Speed Restriction Subset-026 §7.4.2.37
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_GDIR":     DHTB.get_bits(bits, 23, 1),   # 0 = downhill, 1 = uphill
        "G_TSR":      DHTB.get_bits(bits, 24, 8),
    }
    return data

def decode_p143(bits):
    """
    Packet 143 – Session Management with neighbouring Radio Infill Unit Subset-026 §7.4.2.37.1
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_RIU":      DHTB.get_bits(bits, 23, 1),
        "NID_C":      DHTB.get_bits(bits, 24, 10),
        "NID_RIU":    DHTB.get_bits(bits, 34, 14),
        "NID_RADIO":  DHTB.get_bits(bits, 48, 64),
    }
    return data

def decode_p145(bits):
    """
    Packet 145 – Inhibition of balise group message consistency reaction Subset-026 §7.4.2.37.2
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
    }
    return data
    
def decode_p180(bits):
    """
    Packet 180 – LSSMA display toggle order Subset-026 §7.4.2.37.3
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
        "Q_LSSMA":    DHTB.get_bits(bits, 23, 1),
    }
    ptr = 24
    # ---------------------------------------------------------
    # Only if Q_LSSMA = 1 → T_LSSMA
    # ---------------------------------------------------------
    if data["Q_LSSMA"] == 1:
        data["T_LSSMA"] = DHTB.get_bits(bits, ptr, 8)
        ptr += 8
    return data
    
def decode_p181(bits):
    """
    Packet 181 – Generic LS function marker Subset-026 §7.4.2.37.4
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
    }
    return data

def decode_p254(bits):
    """
    Packet 254 – Default balise, loop or RIU information Subset-026 §7.4.2.38
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
        "Q_DIR":      DHTB.get_bits(bits, 8, 2),
        "L_PACKET":   DHTB.get_bits(bits, 10, 13),
    }
    return data

def decode_p255(bits):
    """
    Packet 255 – End of Information Subset-026 §7.4.2.39
    """
    data = {
        "NID_PACKET": DHTB.get_bits(bits, 0, 8),
    }
    return data


