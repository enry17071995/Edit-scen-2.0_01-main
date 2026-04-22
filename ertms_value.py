# ============================================================
# ERTMS / ETCS Subset-026 – Enumerazioni e valori ammessi
# ============================================================
# ------------------------------------------------------------
# A_NVMAXREDADH1 (7.5.0.1)
# ------------------------------------------------------------
# Maximum deceleration under reduced adhesion conditions (1)
# Length: 6 bits
# Resolution: 0.05 m/s²
# Physical range: 0.0 – 3.0 m/s²  (coded values 0 – 60)
# ------------------------------------------------------------
# Coded range (excluding special values)
A_NVMAXREDADH1_RANGE = (0, 60)
# Special / reserved coded values
A_NVMAXREDADH1_SPECIAL_VALUES = {
    61: "No maximum deceleration, display target information in CSM",
    62: "No maximum deceleration, display time to indication in CSM",
    63: "No maximum deceleration, no additional display",
}
# Metadata (useful later, optional but recommended)
A_NVMAXREDADH1_BITS = 6
A_NVMAXREDADH1_RESOLUTION = 0.05  # m/s² per unit
A_NVMAXREDADH1_UNIT = "m/s²"

# ------------------------------------------------------------
# A_NVMAXREDADH2 (7.5.0.2)
# ------------------------------------------------------------
# Maximum deceleration under reduced adhesion conditions (2)
# Length: 6 bits
# Resolution: 0.05 m/s²
# Physical range: 0.0 – 3.0 m/s²  (coded values 0 – 60)
# ------------------------------------------------------------
# Coded range (excluding special values)
A_NVMAXREDADH2_RANGE = (0, 60)
# Special / reserved coded values
A_NVMAXREDADH2_SPECIAL_VALUES = {
    61: "No maximum deceleration, display target information in CSM",
    62: "No maximum deceleration, display time to indication in CSM",
    63: "No maximum deceleration, no additional display",
}
# Metadata
A_NVMAXREDADH2_BITS = 6
A_NVMAXREDADH2_RESOLUTION = 0.05  # m/s² per unit
A_NVMAXREDADH2_UNIT = "m/s²"

#------------------------------------------------------------
# A_NVMAXREDADH3 (7.5.0.3)
# ------------------------------------------------------------
# Maximum deceleration under reduced adhesion conditions (3)
# Length: 6 bits
# Resolution: 0.05 m/s²
# Physical range: 0.0 – 3.0 m/s²  (coded values 0 – 60)
# ------------------------------------------------------------
# Coded range (excluding special values)
A_NVMAXREDADH3_RANGE = (0, 60)
# Special / reserved coded values
A_NVMAXREDADH3_SPECIAL_VALUES = {
    61: "No maximum deceleration, display target information in CSM",
    62: "No maximum deceleration, display time to indication in CSM",
    63: "No maximum deceleration, no additional display",
}
# Metadata (optional but recommended)
A_NVMAXREDADH3_BITS = 6
A_NVMAXREDADH3_RESOLUTION = 0.05  # m/s² per unit
A_NVMAXREDADH3_UNIT = "m/s²"

# ------------------------------------------------------------
# A_NVP12 (7.5.0.4)
# ------------------------------------------------------------
# Lower deceleration limit to determine the set of Kv to be used
# for Conventional Passenger trains
# Length: 6 bits
# Resolution: 0.05 m/s²
# Physical range: 0.0 – 3.15 m/s²  (coded values 0 – 63)
# ------------------------------------------------------------
# Coded physical range (all values valid)
A_NVP12_RANGE = (0, 63)
# Metadata (optional but recommended)
A_NVP12_BITS = 6
A_NVP12_RESOLUTION = 0.05  # m/s² per unit
A_NVP12_UNIT = "m/s²"

# ------------------------------------------------------------
# A_NVP23 (7.5.0.5)
# ------------------------------------------------------------
# Upper deceleration limit to determine the set of Kv to be used
# for Conventional Passenger trains
# Length: 6 bits
# Resolution: 0.05 m/s²
# Physical range: 0.0 – 3.15 m/s²  (coded values 0 – 63)
# ------------------------------------------------------------

A_NVP23_RANGE = (0, 63)

A_NVP23_BITS = 6
A_NVP23_RESOLUTION = 0.05  # m/s² per unit
A_NVP23_UNIT = "m/s²"

# ------------------------------------------------------------
# D_ADHESION (7.5.1.1)
# ------------------------------------------------------------
# Distance to start of area with reduced adhesion factor
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

D_ADHESION_RANGE = (0, 32767)
D_ADHESION_BITS = 15

# ------------------------------------------------------------
# D_AXLELOAD (7.5.1.2)
# ------------------------------------------------------------
# Incremental distance to the start of the next axle load speed profile
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

D_AXLELOAD_RANGE = (0, 32767)
D_AXLELOAD_BITS = 15


# ------------------------------------------------------------
# D_CURRENT (7.5.1.2.1)
# ------------------------------------------------------------
# Distance to change of allowed current consumption
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

D_CURRENT_RANGE = (0, 32767)
D_CURRENT_BITS = 15

# ------------------------------------------------------------
# D_CYCLOC (7.5.1.3)
# ------------------------------------------------------------
# Distance between two position reports from the train
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

# Physical coded range
D_CYCLOC_RANGE = (0, 32766)
# Special / reserved coded values
D_CYCLOC_SPECIAL_VALUES = {
    32767: "The train has not to report cyclically its position",
}
D_CYCLOC_BITS = 15

# ------------------------------------------------------------
# D_DP (7.5.1.4)
# ------------------------------------------------------------
# Distance from the End of Movement Authority to danger point
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

D_DP_RANGE = (0, 32767)
D_DP_BITS = 15

# ------------------------------------------------------------
# D_EMERGENCYSTOP (7.5.1.5)
# ------------------------------------------------------------
# Distance to emergency stop location
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

D_EMERGENCYSTOP_RANGE = (0, 32767)
D_EMERGENCYSTOP_BITS = 15

# ------------------------------------------------------------
# D_ENDTIMERSTARTLOC (7.5.1.6)
# ------------------------------------------------------------
# Distance from the End section timer start location to the End of Movement Authority
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

D_ENDTIMERSTARTLOC_RANGE = (0, 32767)
D_ENDTIMERSTARTLOC_BITS = 15

# ------------------------------------------------------------
# D_GRADIENT (7.5.1.7)
# ------------------------------------------------------------
# Incremental distance to next change of gradient
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

D_GRADIENT_RANGE = (0, 32767)
D_GRADIENT_BITS = 15

# ------------------------------------------------------------
# D_INFILL (7.5.1.8)
# ------------------------------------------------------------
# Distance to location where to connect/disconnect to a radio infill unit
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

D_INFILL_RANGE = (0, 32767)
D_INFILL_BITS = 15

# ------------------------------------------------------------
# D_LEVELTR (7.5.1.9)
# ------------------------------------------------------------
# Distance to level transition
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------

# Physical coded range
D_LEVELTR_RANGE = (0, 32766)
# Special / reserved coded values
D_LEVELTR_SPECIAL_VALUES = {
    32767: "Level transition is performed upon receipt of the order",
}
D_LEVELTR_BITS = 15

# ------------------------------------------------------------
# D_LINK (7.5.1.10)
# ------------------------------------------------------------
# Incremental linking distance to next linked balise group
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_LINK_RANGE = (0, 32767)
D_LINK_BITS = 15

# ------------------------------------------------------------
# D_LOC  (7.5.1.11)
# ------------------------------------------------------------
# Incremental distance between locations where the train has 
# to report its position. 
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_LOC_RANGE = (0, 32767)
D_LOC_BITS = 15

# ------------------------------------------------------------
# D_LOOP (7.5.1.12)
# ------------------------------------------------------------
# Distance between EOLM and start of loop
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
# Physical coded range
D_LOOP_RANGE = (0, 32766)
# Special / reserved coded values
D_LOOP_SPECIAL_VALUES = {
    32767: "Unknown",
}
D_LOOP_BITS = 15

# ------------------------------------------------------------
# D_LRBG (7.5.1.13)
# ------------------------------------------------------------
# Distance between the last relevant balise group and the estimated
# front end of the train
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_LRBG_RANGE = (0, 32766)
D_LRBG_SPECIAL_VALUES = {
    32767: "Unknown",
}
D_LRBG_BITS = 15
# ------------------------------------------------------------
# D_LX (7.5.1.13.1)
# ------------------------------------------------------------
# Distance to LX start location
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_LX_RANGE = (0, 32767)
D_LX_BITS = 15

# ------------------------------------------------------------
# D_MAMODE (7.5.1.14)
# ------------------------------------------------------------
# Incremental distance to the start of the next Mode Profile
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_MAMODE_RANGE = (0, 32767)
D_MAMODE_BITS = 15

# ------------------------------------------------------------
# D_NOVTRP (7.5.1.15)
# ------------------------------------------------------------
# Maximum distance for overriding the train trip
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_NOVTRP_RANGE = (0, 32767)
D_NOVTRP_BITS = 15

# ------------------------------------------------------------
# D_NVPOTRP (7.5.1.16)
# ------------------------------------------------------------
# Maximum distance for reversing in Post Trip mode
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_NVOTRP_RANGE = (0, 32767)
D_NVOTRP_BITS = 15

# ------------------------------------------------------------
# D_NVROLL (7.5.1.17)
# ------------------------------------------------------------
# Roll away distance limit
# Used for Roll Away Protection and Reverse Movement Protection
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_NVROLL_RANGE = (0, 32766)
D_NVROLL_SPECIAL_VALUES = {
    32767: "Infinity (no roll away distance limit)",
}
D_NVROLL_BITS = 15

# ------------------------------------------------------------
# D_NVSTFF (7.5.1.18)
# ------------------------------------------------------------
# Maximum distance for running in Staff Responsible mode
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_NVSTFF_RANGE = (0, 32766)
D_NVSTFF_SPECIAL_VALUES = {
    32767: "Infinity (no distance limit)",
}
D_NVSTFF_BITS = 15

# ------------------------------------------------------------
# D_OL (7.5.1.19)
# ------------------------------------------------------------
# Distance from the End of Movement Authority to the end of overlap
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_OL_RANGE = (0, 32767)
D_OL_BITS = 15

# ------------------------------------------------------------
# D_PBD (7.5.1.19.1)
# ------------------------------------------------------------
# Permitted Braking Distance
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_PBD_RANGE = (0, 32767)
D_PBD_BITS = 15

# ------------------------------------------------------------
# D_PBDSR (7.5.1.19.2)
# ------------------------------------------------------------
# Incremental distance to the start of the next speed restriction
# to ensure permitted braking distance
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_PBDSR_RANGE = (0, 32767)
D_PBDSR_BITS = 15

# ------------------------------------------------------------
# D_POSOFF (7.5.1.20)
# ------------------------------------------------------------
# Offset from the location reference of the geographical position
# reference balise group to the related track kilometre reference
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_POSOFF_RANGE = (0, 32767)
D_POSOFF_BITS = 15

# ------------------------------------------------------------
# D_RBCTR (7.5.1.21)
# ------------------------------------------------------------
# Distance to RBC transition
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_RBCTR_RANGE = (0, 32767)
D_RBCTR_BITS = 15

# ------------------------------------------------------------
# D_REF (7.5.1.22)
# ------------------------------------------------------------
# Reference distance between LRBG and new shifted location reference
# Length: 16 bits (two's complement)
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_REF_RANGE = (-32768, 32767)
D_REF_BITS = 16
D_REF_SIGNED = True

# ------------------------------------------------------------
# D_REVERSE (7.5.1.23)
# ------------------------------------------------------------
# Maximum distance to run in Reverse (RV) mode
# Distance from reference location to end location of the reverse run
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_REVERSE_RANGE = (0, 32766)
D_REVERSE_SPECIAL_VALUES = {
    32767: "Infinity (no maximum reverse distance)",
}
D_REVERSE_BITS = 15

# ------------------------------------------------------------
# D_SECTIONTIMERSTOPLOC (7.5.1.24)
# ------------------------------------------------------------
# Distance from the beginning of the section to the Section Timeout stop location
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_SECTIONTIMERSTOPLOC_RANGE = (0, 32767)
D_SECTIONTIMERSTOPLOC_BITS = 15

# ------------------------------------------------------------
# D_SR (7.5.1.25)
# ------------------------------------------------------------
# Distance that can be run in Staff Responsible (SR) mode
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_SR_RANGE = (0, 32766)
D_SR_SPECIAL_VALUES = {
    32767: "Infinity (no distance limit in SR mode)",
}
D_SR_BITS = 15

# ------------------------------------------------------------
# D_STARTOL (7.5.1.26)
# ------------------------------------------------------------
# Distance from the overlap timer start location to the End of Movement Authority
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_STARTOL_RANGE = (0, 32767)
D_STARTOL_BITS = 15

# ------------------------------------------------------------
# D_STARTREVERSE (7.5.1.27)
# ------------------------------------------------------------
# Distance to start of reversing permitted area
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_STARTREVERSE_RANGE = (0, 32767)
D_STARTREVERSE_BITS = 15

# ------------------------------------------------------------
# D_STATIC (7.5.1.28)
# ------------------------------------------------------------
# Incremental distance to next discontinuity in an international SSP profile
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_STATIC_RANGE = (0, 32767)
D_STATIC_BITS = 15

# ------------------------------------------------------------
# D_SUITABILITY (7.5.1.29)
# ------------------------------------------------------------
# Distance to change in route suitability
# Incremental distance to where the route suitability data changes
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_SUITABILITY_RANGE = (0, 32767)
D_SUITABILITY_BITS = 15

# ------------------------------------------------------------
# D_TAFDISPLAY (7.5.1.30)
# ------------------------------------------------------------
# Distance from where a track ahead free request shall be displayed
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_TAFDISPLAY_RANGE = (0, 32767)
D_TAFDISPLAY_BITS = 15

# ------------------------------------------------------------
# D_TEXTDISPLAY (7.5.1.31)
# ------------------------------------------------------------
# Distance from where a text shall be displayed
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_TEXTDISPLAY_RANGE = (0, 32766)
D_TEXTDISPLAY_SPECIAL_VALUES = {
    32767: "The display of the text shall not be distance limited",
}
D_TEXTDISPLAY_BITS = 15

# ------------------------------------------------------------
# D_TRACKINIT (7.5.1.32)
# ------------------------------------------------------------
# Distance to start of empty profile / resume of track description
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_TRACKINIT_RANGE = (0, 32767)
D_TRACKINIT_BITS = 15

# ------------------------------------------------------------
# D_TRACKCOND (7.5.1.33)
# ------------------------------------------------------------
# Incremental distance to where the track conditions change
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_TRACKCOND_RANGE = (0, 32767)
D_TRACKCOND_BITS = 15

# ------------------------------------------------------------
# D_TRACTION (7.5.1.34)
# ------------------------------------------------------------
# Distance to change of traction
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_TRACTION_RANGE = (0, 32767)
D_TRACTION_BITS = 15

# ------------------------------------------------------------
# D_TSR (7.5.1.35)
# ------------------------------------------------------------
# Distance to beginning of temporary speed restriction
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_TSR_RANGE = (0, 32767)
D_TSR_BITS = 15

# ------------------------------------------------------------
# D_VALIDNV (7.5.1.36)
# ------------------------------------------------------------
# Distance to start of validity of national values
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
D_VALIDNV_RANGE = (0, 32766)
D_VALIDNV_SPECIAL_VALUES = {
    32767: "Now (National Values are immediately applicable)",
}
D_VALIDNV_BITS = 15

# ------------------------------------------------------------
# G_A (7.5.1.37)
# ------------------------------------------------------------
# Absolute value of the engineered gradient
# Length: 8 bits
# Resolution: 1 ‰
# ------------------------------------------------------------
G_A_RANGE = (0, 254)
G_A_SPECIAL_VALUES = {
    255: "Non-numerical value: gradient description ends at D_GRADIENT(n)",
}
G_A_BITS = 8
G_A_RESOLUTION = 1      # ‰ per unit
G_A_UNIT = "‰"

# ------------------------------------------------------------
# G_PBDSR (7.5.1.37.1)
# ------------------------------------------------------------
# Default gradient for PBD speed restriction
# Length: 8 bits
# Resolution: 1 ‰
# ------------------------------------------------------------
G_PBDSR_RANGE = (0, 255)
G_PBDSR_BITS = 8
G_PBDSR_RESOLUTION = 1
G_PBDSR_UNIT = "‰"

# ------------------------------------------------------------
# G_TSR (7.5.1.38)
# ------------------------------------------------------------
# Default gradient for TSR supervision
# Length: 8 bits
# Resolution: 1 ‰
# ------------------------------------------------------------
G_TSR_RANGE = (0, 255)
G_TSR_BITS = 8
G_TSR_UNIT = "‰"

# ------------------------------------------------------------
# L_ACKLEVELTR (7.5.1.39)
# ------------------------------------------------------------
# Length of the acknowledgement area in rear of the required level
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_ACKLEVELTR_RANGE = (0, 32767)
L_ACKLEVELTR_BITS = 15

# ------------------------------------------------------------
# L_ACKMAMODE (7.5.1.40)
# ------------------------------------------------------------
# Length of the acknowledgement area in rear of the start of the required mode
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_ACKMAMODE_RANGE = (0, 32767)
L_ACKMAMODE_BITS = 15

# ------------------------------------------------------------
# L_ADHESION (7.5.1.41)
# ------------------------------------------------------------
# Length for which the reduced adhesion factor applies
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_ADHESION_RANGE = (0, 32767)
L_ADHESION_BITS = 15

# ------------------------------------------------------------
# L_AXLELOAD (7.5.1.42)
# ------------------------------------------------------------
# Length of speed restriction due to axle load
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_AXLELOAD_RANGE = (0, 32767)
L_AXLELOAD_BITS = 15

# ------------------------------------------------------------
# L_DOUBTOVER (7.5.1.43)
# ------------------------------------------------------------
# Over-reading amount plus the Q_LOCACC of the LRBG
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_DOUBTOVER_RANGE = (0, 32766)
L_DOUBTOVER_SPECIAL_VALUES = {
    32767: "Unknown",
}
L_DOUBTOVER_BITS = 15

# ------------------------------------------------------------
# L_DOUBTUNDER (7.5.1.44)
# ------------------------------------------------------------
# Under-reading amount plus the Q_LOCACC of the LRBG
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_DOUBTUNDER_RANGE = (0, 32766)
L_DOUBTUNDER_SPECIAL_VALUES = {
    32767: "Unknown",
}
L_DOUBTUNDER_BITS = 15

# ------------------------------------------------------------
# L_ENDSECTION (7.5.1.45)
# ------------------------------------------------------------
# Length of the End section in the Movement Authority
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_ENDSECTION_RANGE = (0, 32767)
L_ENDSECTION_BITS = 15

# ------------------------------------------------------------
# L_LOOP (7.5.1.46)
# ------------------------------------------------------------
# Length of loop starting from the distance indicated by D_LOOP
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_LOOP_RANGE = (0, 32766)
L_LOOP_SPECIAL_VALUES = {
    32767: "Unknown",
}
L_LOOP_BITS = 15

# ------------------------------------------------------------
# L_LX (7.5.1.46.1)
# ------------------------------------------------------------
# Length of the LX area
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_LX_RANGE = (0, 32767)
L_LX_BITS = 15

# ------------------------------------------------------------
# L_MAMODE (7.5.1.47)
# ------------------------------------------------------------
# Length of the area of the required mode
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_MAMODE_RANGE = (0, 32766)
L_MAMODE_SPECIAL_VALUES = {
    32767: "Infinity (no limit for mode area)",
}
L_MAMODE_BITS = 15

# ------------------------------------------------------------
# L_MESSAGE (7.5.1.48)
# ------------------------------------------------------------
# Message length in bytes including all packets and header
# Length: 10 bits
# Resolution: 1 byte
# ------------------------------------------------------------
L_MESSAGE_RANGE = (0, 1023)
L_MESSAGE_BITS = 10
L_MESSAGE_UNIT = "byte"

# ------------------------------------------------------------
# L_NVKRINT (7.5.1.48.1)
# ------------------------------------------------------------
# Train length step used to define the integrated correction factor Kr
# Length: 5 bits
# Part of National Values
# ------------------------------------------------------------
# Coded domain
L_NVKRINT_RANGE = (0, 31)
L_NVKRINT_BITS = 5
# Mapping from coded value to physical train length (meters)
L_NVKRINT_VALUES = {
    0: 0,
    1: 25,
    2: 50,
    3: 75,
    4: 100,
    5: 150,
    6: 200,
    7: 300,
    8: 400,
    9: 500,
    10: 600,
    11: 700,
    12: 800,
    13: 900,
    14: 1000,
    15: 1100,
    16: 1200,
    17: 1300,
    18: 1400,
    19: 1500,
    20: 1600,
    21: 1700,
    22: 1800,
    23: 1900,
    24: 2000,
    25: 2100,
    26: 2200,
    27: 2300,
    28: 2400,
    29: 2500,
    30: 2600,
    31: 2700,
}

# ------------------------------------------------------------
# L_PACKET (7.5.1.49)
# ------------------------------------------------------------
# Packet length
# Indicates the length of the packet in bits, including all bits
# of the packet header
# Length: 13 bits
# Resolution: 1 bit
# ------------------------------------------------------------
L_PACKET_RANGE = (0, 8191)
L_PACKET_BITS = 13
L_PACKET_UNIT = "bit"

# ------------------------------------------------------------
# L_PBDSR (7.5.1.49.1)
# ------------------------------------------------------------
# Length of speed restriction to ensure permitted braking distance
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_PBDSR_RANGE = (0, 32767)
L_PBDSR_BITS = 15

# ------------------------------------------------------------
# L_REVERSEAREA (7.5.1.50)
# ------------------------------------------------------------
# Length of the reversing permitted area
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_REVERSEAREA_RANGE = (0, 32767)
L_REVERSEAREA_BITS = 15

# ------------------------------------------------------------
# L_SECTION (7.5.1.51)
# ------------------------------------------------------------
# Length of section in the Movement Authority
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_SECTION_RANGE = (0, 32767)
L_SECTION_BITS = 15

# ------------------------------------------------------------
# L_STOPLX (7.5.1.51.1)
# ------------------------------------------------------------
# Length of the stopping area in rear of the start location of the LX area
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_STOPLX_RANGE = (0, 32767)
L_STOPLX_BITS = 15

# ------------------------------------------------------------
# L_TAFDISPLAY (7.5.1.52)
# ------------------------------------------------------------
# Length on which a track ahead free request shall be displayed
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_TAFDISPLAY_RANGE = (0, 32767)
L_TAFDISPLAY_BITS = 15

# ------------------------------------------------------------
# L_TEXT (7.5.1.53)
# ------------------------------------------------------------
# Length of text string
# L_TEXT defines the length of a text string (L_TEXT * X_TEXT)
# Length: 8 bits
# Resolution: 1 text string element
# ------------------------------------------------------------
L_TEXT_RANGE = (0, 255)
L_TEXT_BITS = 8
L_TEXT_UNIT = "text_element"

# ------------------------------------------------------------
# L_TEXTDISPLAY (7.5.1.54)
# ------------------------------------------------------------
# Length on which a text shall be displayed
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_TEXTDISPLAY_RANGE = (0, 32766)
L_TEXTDISPLAY_SPECIAL_VALUES = {
    32767: "The display of the text shall not be distance limited",
}
L_TEXTDISPLAY_BITS = 15

# ------------------------------------------------------------
# L_TRACKCOND (7.5.1.55)
# ------------------------------------------------------------
# Length for which the defined track condition is valid
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_TRACKCOND_RANGE = (0, 32767)
L_TRACKCOND_BITS = 15

# ------------------------------------------------------------
# L_TRAIN (7.5.1.56)
# ------------------------------------------------------------
# Absolute real train length
# Length: 12 bits
# Resolution: 1 m
# ------------------------------------------------------------
L_TRAIN_RANGE = (0, 4095)
L_TRAIN_BITS = 12
L_TRAIN_UNIT = "m"

# ------------------------------------------------------------
# L_TRAININT (7.5.1.57)
# ------------------------------------------------------------
# Safe train length
# Length: 15 bits
# Resolution: 1 m
# ------------------------------------------------------------
L_TRAININT_RANGE = (0, 32767)
L_TRAININT_BITS = 15
L_TRAININT_UNIT = "m"

# ------------------------------------------------------------
# L_TSR (7.5.1.58)
# ------------------------------------------------------------
# Length of the temporary speed restriction
# Length: 15 bits
# Resolution depends on Q_SCALE (10 cm / 1 m / 10 m)
# ------------------------------------------------------------
L_TSR_RANGE = (0, 32767)
L_TSR_BITS = 15

# ------------------------------------------------------------
# M_ACK (7.5.1.59)
# ------------------------------------------------------------
# Qualifier for acknowledgement request
# Length: 1 bit
# ------------------------------------------------------------
M_ACK_VALUES = {
    0: "No acknowledgement required",
    1: "Acknowledgement required",
}
M_ACK_BITS = 1

# ------------------------------------------------------------
# M_ADHESION (7.5.1.60)
# ------------------------------------------------------------
# Adhesion factor
# Length: 1 bit
# ------------------------------------------------------------
M_ADHESION_VALUES = {
    0: "Slippery rail",
    1: "Non slippery rail",
}
M_ADHESION_BITS = 1

# ------------------------------------------------------------
# M_AIRTIGHT (7.5.1.61)
# ------------------------------------------------------------
# Airtight system presence
# Indicates whether the train is fitted with an airtight system or not
# Length: 2 bits
# ------------------------------------------------------------
M_AIRTIGHT_VALUES = {
    0b00: "Not fitted",
    0b01: "Fitted",
    0b10: "Spare",
    0b11: "Spare",
}
M_AIRTIGHT_BITS = 2

# ------------------------------------------------------------
# M_AXLELOADCAT (7.5.1.62)
# ------------------------------------------------------------
# Axle load category
# Length: 7 bits
# ------------------------------------------------------------
M_AXLELOADCAT_VALUES = {
    0: {"label": "A", "valid": True},
    1: {"label": "HS17", "valid": True},
    2: {"label": "B1", "valid": True},
    3: {"label": "B2", "valid": True},
    4: {"label": "C2", "valid": True},
    5: {"label": "C3", "valid": True},
    6: {"label": "C4", "valid": True},
    7: {"label": "D2", "valid": True},
    8: {"label": "D3", "valid": True},
    9: {"label": "D4", "valid": True},
    10: {"label": "D4XL", "valid": True},
    11: {"label": "E4", "valid": True},
    12: {"label": "E5", "valid": True},
    # 13–127 are Spare
}
for v in range(0, 127):
    if v not in M_AXLELOADCAT_VALUES:
        M_AXLELOADCAT_VALUES[v] = {
            "label": "Spare",
            "valid": False,
        }
M_AXLELOADCAT_BITS = 7

# ------------------------------------------------------------
# M_CURRENT (7.5.1.62.1)
# ------------------------------------------------------------
# Allowed current consumption
# Length: 10 bits
# Resolution: 10 A
# ------------------------------------------------------------

# Coded physical range (0–1000 → 0–10000 A)
M_CURRENT_RANGE = (0, 1000)
# Special / reserved coded values
M_CURRENT_SPECIAL_VALUES = {
    1023: "No restriction for current consumption",
}
# Reserved (spare) range: 1001–1022
M_CURRENT_BITS = 10
M_CURRENT_UNIT = "A"
M_CURRENT_RESOLUTION = 10  # Amperes per unit

# ------------------------------------------------------------
# M_DUP (7.5.1.63)
# ------------------------------------------------------------
# Duplicate balise qualifier
# Length: 2 bits
# ------------------------------------------------------------

M_DUP_VALUES = {
    0: {
        "label": "No duplicates",
        "valid": True,
    },
    1: {
        "label": "Duplicate of the next balise",
        "valid": True,
    },
    2: {
        "label": "Duplicate of the previous balise",
        "valid": True,
    },
    3: {
        "label": "Spare",
        "valid": True,
    },
}
M_DUP_BITS = 2

# ------------------------------------------------------------
# M_ERROR (7.5.1.64)
# ------------------------------------------------------------
# Identifier of the type of error
# Length: 8 bits
# ------------------------------------------------------------

M_ERROR_VALUES = {
    0: {
        "label": "Balise group linking consistency error",
        "valid": True,
    },
    1: {
        "label": "Linked balise group message consistency error",
        "valid": True,
    },
    2: {
        "label": "Unlinked balise group message consistency error",
        "valid": True,
    },
    3: {
        "label": "Radio message consistency error",
        "valid": True,
    },
    4: {
        "label": "Radio sequence error",
        "valid": True,
    },
    5: {
        "label": "Radio safe connection error",
        "valid": True,
    },
    6: {
        "label": "Safety critical fault",
        "valid": True,
    },
    7: {
        "label": "Double linking error",
        "valid": True,
    },
    8: {
        "label": "Double repositioning error",
        "valid": True,
    },
    # 9–255 Spare
    
}
for v in range(0, 255):
    if v not in M_ERROR_VALUES:
        M_ERROR_VALUES[v] = {
            "label": "Spare",
            "valid": False,
        }
M_ERROR_BITS = 8

# ------------------------------------------------------------
# M_LEVEL (7.5.1.65)
# ------------------------------------------------------------
# Current Operating Level
# Length: 3 bits
# ------------------------------------------------------------
M_LEVEL_VALUES = {
    0: "Level 0",
    1: "Level NTC specified by NID_NTC",
    2: "Level 1",
    3: "Level 2",
    4: "Level 3",
    5: "Spare",
    6: "Spare",
    7: "Spare",
}
M_LEVEL_BITS = 3

# ------------------------------------------------------------
# M_LEVELTEXTDISPLAY (7.5.1.66)
# ------------------------------------------------------------
# Onboard operating level for text display
# The text is displayed when entering or remaining in the defined level
# Length: 3 bits
# ------------------------------------------------------------
M_LEVELTEXTDISPLAY_VALUES = {
    0: "Level 0",
    1: "Level NTC specified by NID_NTC",
    2: "Level 1",
    3: "Level 2",
    4: "Level 3",
    5: "Text display not limited by level",
    6: "Spare",
    7: "Spare",
}
M_LEVELTEXTDISPLAY_BITS = 3

# ------------------------------------------------------------
# M_LEVELTR (7.5.1.67)
# ------------------------------------------------------------
# Required level
# Length: 3 bits
# ------------------------------------------------------------
M_LEVELTR_VALUES = {
    0: "Level 0",
    1: "Level NTC specified by NID_NTC",
    2: "Level 1",
    3: "Level 2",
    4: "Level 3",
    5: "Spare",
    6: "Spare",
    7: "Spare",
}
M_LEVELTR_BITS = 3

# ------------------------------------------------------------
# M_LINEGAUGE (7.5.1.67.1)
# ------------------------------------------------------------
# Line gauge
# Defining which loading gauge(s) are permitted on a line
# Length: 8 bits
# Bitset field (multiple gauges can be combined)
# ------------------------------------------------------------
M_LINEGAUGE_BITS = 8
# Bit masks for permitted loading gauges
M_LINEGAUGE_G1 = 0b00000001
M_LINEGAUGE_GA = 0b00000010
M_LINEGAUGE_GB = 0b00000100
M_LINEGAUGE_GC = 0b00001000
M_LINEGAUGE_LABELS = {
    M_LINEGAUGE_G1: "G1",
    M_LINEGAUGE_GA: "GA",
    M_LINEGAUGE_GB: "GB",
    M_LINEGAUGE_GC: "GC",
}
# Other bit combinations are reserved / spare according to Subset-026


# ------------------------------------------------------------
# M_LOADINGGAUGE (7.5.1.68)
# ------------------------------------------------------------
# Loading gauge
# Defining the loading gauge profile of a train
# Length: 8 bits
# ------------------------------------------------------------

M_LOADINGGAUGE_VALUES = {
    0: {
        "label": "Not compatible with any interoperable loading gauge",
        "valid": False,
    },
    1: {
        "label": "G1",
        "valid": True,
    },
    2: {
        "label": "GA",
        "valid": True,
    },
    3: {
        "label": "GB",
        "valid": True,
    },
    4: {
        "label": "GC",
        "valid": True,
    },
    # 5–255 Spare
}
for v in range(0, 255):
    if v not in M_LOADINGGAUGE_VALUES:
        M_LOADINGGAUGE_VALUES[v] = {
            "label": "Spare",
            "valid": False,
        }
M_LOADINGGAUGE_BITS = 8


# ------------------------------------------------------------
# M_LOC (7.5.1.69)
# ------------------------------------------------------------
# Special location/moment where the train has to report its position
# Length: 3 bits
# ------------------------------------------------------------
M_LOC_VALUES = {
    0b000: "Now (position report sent upon receipt of the order)",
    0b001: "Every LRBG compliant balise group",
    0b010: "Do not send position report on passage of LRBG compliant balise group",
    0b011: "Spare",
    0b100: "Spare",
    0b101: "Spare",
    0b110: "Spare",
    0b111: "Spare",
}
M_LOC_BITS = 3

# ------------------------------------------------------------
# M_MAMODE (7.5.1.70)
# ------------------------------------------------------------
# Required mode for a part of the Movement Authority
# Length: 2 bits
# ------------------------------------------------------------
M_MAMODE_VALUES = {
    0b00: "On Sight",
    0b01: "Shunting",
    0b10: "Limited Supervision",
    0b11: "Spare",
}
M_MAMODE_BITS = 2

# ------------------------------------------------------------
# M_MCOUNT (7.5.1.71)
# ------------------------------------------------------------
# Message counter
# Length: 8 bits
# ------------------------------------------------------------
# Coded numeric range
M_MCOUNT_RANGE = (0, 253)
# Special coded values
M_MCOUNT_SPECIAL_VALUES = {
    254: "The telegram never fits any message of the group",
    255: "The telegram fits with all telegrams of the same balise group",
}
M_MCOUNT_BITS = 8

# ------------------------------------------------------------
# M_MODE (7.5.1.72)
# ------------------------------------------------------------
# Onboard operating mode
# Length: 4 bits
# ------------------------------------------------------------
M_MODE_VALUES = {
    0: "Full Supervision",
    1: "On Sight",
    2: "Staff Responsible",
    3: "Shunting",
    4: "Unfitted",
    5: "Sleeping",
    6: "Stand By",
    7: "Trip",
    8: "Post Trip",
    9: "System Failure",
    10: "Isolation",
    11: "Non Leading",
    12: "Limited Supervision",
    13: "National System",
    14: "Reversing",
    15: "Passive Shunting",
}
M_MODE_BITS = 4

# ------------------------------------------------------------
# M_MODETEXTDISPLAY (7.5.1.73)
# ------------------------------------------------------------
# Onboard operating mode for text display
# The text is displayed when entering or remaining in the defined mode
# Length: 4 bits
# ------------------------------------------------------------
M_MODETEXTDISPLAY_VALUES = {
    0: "Full Supervision",
    1: "On Sight",
    2: "Staff Responsible",
    3: "Spare",
    4: "Unfitted",
    5: "Spare",
    6: "Stand By",
    7: "Trip",
    8: "Post Trip",
    9: "Spare",
    10: "Spare",
    11: "Spare",
    12: "Limited Supervision",
    13: "Spare",
    14: "Reversing",
    15: "Text display not limited by mode",
}
M_MODETEXTDISPLAY_BITS = 4

# ------------------------------------------------------------
# M_NVAVADH (7.5.1.73.1)
# ------------------------------------------------------------
# Weighting factor for available wheel/rail adhesion
# This variable is part of the National Values.
# Length: 5 bits
# Resolution: 0.05
# ------------------------------------------------------------
# Coded physical range (0.00 – 1.00)
M_NVAVDH_RANGE = (0, 20)
# Reserved (spare) coded values: 21–31

M_NVAVDH_BITS = 5
M_NVAVDH_RESOLUTION = 0.05

# ------------------------------------------------------------
# M_NVCONTACT (7.5.1.74)
# ------------------------------------------------------------
# T_NVCONTACT reaction
# Indicates the reaction to be performed when T_NVCONTACT timer elapses
# This variable is part of the National Values.
# Length: 2 bits
# ------------------------------------------------------------
M_NVCONTACT_VALUES = {
    0b00: "Train trip",
    0b01: "Apply service brake",
    0b10: "No reaction",
    0b11: "Spare",
}
M_NVCONTACT_BITS = 2

# ------------------------------------------------------------
# M_NVDERUN (7.5.1.75)
# ------------------------------------------------------------
# Entry of Driver ID permitted while running
# This variable is part of the National Values.
# Length: 1 bit
# ------------------------------------------------------------
M_NVDERUN_VALUES = {
    0: "No",
    1: "Yes",
}
M_NVDERUN_BITS = 1

# ------------------------------------------------------------
# M_NVEBCL (7.5.1.75.1)
# ------------------------------------------------------------
# Confidence level for emergency brake safe deceleration on dry rails
# This variable is part of the National Values.
# Length: 4 bits
# ------------------------------------------------------------
M_NVEBCL_VALUES = {
    0: "Confidence level = 50 %",
    1: "Confidence level = 90 %",
    2: "Confidence level = 99 %",
    3: "Confidence level = 99.9 %",
    4: "Confidence level = 99.99 %",
    5: "Confidence level = 99.999 %",
    6: "Confidence level = 99.9999 %",
    7: "Confidence level = 99.99999 %",
    8: "Confidence level = 99.999999 %",
    9: "Confidence level = 99.9999999 %",
    10: "Spare",
    11: "Spare",
    12: "Spare",
    13: "Spare",
    14: "Spare",
    15: "Spare",
}
M_NVEBCL_BITS = 4
# ------------------------------------------------------------
# M_NVKRINT (7.5.1.75.2)
# ------------------------------------------------------------
# Integrated correction factor Kr (train length dependent)
# This variable is part of the National Values.
# Length: 5 bits
# Resolution: 0.05
# ------------------------------------------------------------
M_NVKRINT_RANGE = (0, 31)
M_NVKRINT_BITS = 5
M_NVKRINT_RESOLUTION = 0.05

# ------------------------------------------------------------
# M_NVKTINT (7.5.1.75.3)
# ------------------------------------------------------------
# Integrated correction factor Kt
# This variable is part of the National Values.
# Length: 5 bits
# Resolution: 0.05
# ------------------------------------------------------------
M_NVKTINT_RANGE = (0, 31)
M_NVKTINT_BITS = 5
M_NVKTINT_RESOLUTION = 0.05

# ------------------------------------------------------------
# M_NVKVINT (7.5.1.75.4)
# ------------------------------------------------------------
# Integrated correction factor Kv (speed dependent)
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 0.02
# ------------------------------------------------------------
M_NVKVINT_RANGE = (0, 127)
M_NVKVINT_BITS = 7
M_NVKVINT_RESOLUTION = 0.02

# ------------------------------------------------------------
# M_PLATFORM (7.5.1.75.5)
# ------------------------------------------------------------
# Type of platform
# Nominal height of platform above rail level (TSI INF)
# This variable is part of the National Values.
# Length: 4 bits
# ------------------------------------------------------------
M_PLATFORM_VALUES = {
    0b0000: "200 mm",
    0b0001: "300–380 mm",
    0b0010: "550 mm",
    0b0011: "580 mm",
    0b0100: "680 mm",
    0b0101: "685 mm",
    0b0110: "730 mm",
    0b0111: "760 mm",
    0b1000: "840 mm",
    0b1001: "900 mm",
    0b1010: "915 mm",
    0b1011: "920 mm",
    0b1100: "960 mm",
    0b1101: "1100 mm",
    0b1110: "Spare",
    0b1111: "Spare",
}
M_PLATFORM_BITS = 4

# ------------------------------------------------------------
# M_POSITION (7.5.1.76)
# ------------------------------------------------------------
# Track kilometre reference value
# Used as reference by the geographical position reporting function
# Length: 24 bits
# Resolution: 1 m
# ------------------------------------------------------------
# Coded physical range
M_POSITION_RANGE = (0, 9_999_999)
# Special / reserved coded values
M_POSITION_SPECIAL_VALUES = {
    16_777_215: (
        "No more geographical position calculation after this reference location"
    ),
}
M_POSITION_BITS = 24
M_POSITION_UNIT = "m"
M_POSITION_RESOLUTION = 1

# ------------------------------------------------------------
# M_TRACKCOND (7.5.1.77)
# ------------------------------------------------------------
# Type of track condition
# Length: 4 bits
# ------------------------------------------------------------
M_TRACKCOND_VALUES = {
    0b0000: "Non stopping area (initial state: stopping permitted)",
    0b0001: "Tunnel stopping area (initial state: no tunnel stopping area)",
    0b0010: "Sound horn (initial state: no request for sound horn)",
    0b0011: "Powerless section (low pantograph)",
    0b0100: "Radio hole (stop supervising T_NVCONTACT)",
    0b0101: "Air tightness (initial state: no request)",
    0b0110: "Switch off regenerative brake (initial state: on)",
    0b0111: "Switch off eddy current brake for service brake (initial state: on)",
    0b1000: "Switch off magnetic shoe brake (initial state: on)",
    0b1001: "Powerless section (main power switch off)",
    0b1010: "Switch off eddy current brake for emergency brake (initial state: on)",
    0b1011: "Spare",
    0b1100: "Spare",
    0b1101: "Spare",
    0b1110: "Spare",
    0b1111: "Spare",
}
M_TRACKCOND_BITS = 4

# ------------------------------------------------------------
# M_VOLTAGE (7.5.1.78)
# ------------------------------------------------------------
# Traction system voltage
# Indicates the voltage of the traction system installed on a line
# Length: 4 bits
# ------------------------------------------------------------
M_VOLTAGE_VALUES = {
    0: "Line not fitted with any traction system",
    1: "AC 25 kV 50 Hz",
    2: "AC 15 kV 16.7 Hz",
    3: "DC 3 kV",
    4: "DC 1.5 kV",
    5: "DC 600 / 750 V",
    6: "Spare",
    7: "Spare",
    8: "Spare",
    9: "Spare",
    10: "Spare",
    11: "Spare",
    12: "Spare",
    13: "Spare",
    14: "Spare",
    15: "Spare",
}
M_VOLTAGE_BITS = 4

# ------------------------------------------------------------
# M_VERSION (7.5.1.79)
# ------------------------------------------------------------
# Chiave = valore decimale (7 bit)
# Ogni voce descrive:
# - label: testo per la UI
# - valid: ammesso per inserimento manuale
# ------------------------------------------------------------

M_VERSION_VALUES = {
    0: {
        "label": "Legacy version (EEIG / SRS / UIC A200)",
        "valid": False,
    },
    16: {
        "label": "Version 1.0 (SRS 1.2.0)",
        "valid": True,
    },
    17: {
        "label": "Version 1.1 (SRS 3.3.0)",
        "valid": True,
    },
    18: {
        "label": "Not valid",
        "valid": False,
    },
    32: {
        "label": "Version 2.0 (SRS 3.3.0)",
        "valid": True,
    },
    33: {
        "label": "Version 2.1 (SRS 3.5.0)",
        "valid": True,
    },
}

# Tutti gli altri valori a 7 bit (0..127 non già elencati)
# sono "Reserved for future use" e VALIDI secondo Subset
for v in range(0, 128):
    if v not in M_VERSION_VALUES:
        M_VERSION_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }
M_VERSION_BITS = 7

# ------------------------------------------------------------
# N_AXLE (7.5.1.79.1)
# ------------------------------------------------------------
# Axle number of the engine
# Number of axles of the single unit where the onboard equipment is fitted
# Length: 10 bits
# ------------------------------------------------------------
# Coded physical range
N_AXLE_RANGE = (0, 1022)
# Special coded values
N_AXLE_SPECIAL_VALUES = {
    1023: "Unknown",
}
N_AXLE_BITS = 10

# ------------------------------------------------------------
# N_ITER (7.5.1.80)
# ------------------------------------------------------------
# Number of iterations of a data set following this variable in a packet
# Length: 5 bits
# ------------------------------------------------------------
N_ITER_RANGE = (0, 31)
N_ITER_BITS = 5

# ------------------------------------------------------------
# N_PIG (7.5.1.81)
# ------------------------------------------------------------
# Position in Group
# Defines the relative position in a balise group
# Length: 3 bits
# ------------------------------------------------------------

N_PIG_VALUES = {
    0: "1st in balise group",
    1: "2nd in balise group",
    2: "3rd in balise group",
    3: "4th in balise group",
    4: "5th in balise group",
    5: "6th in balise group",
    6: "7th in balise group",
    7: "8th in balise group",
}
N_PIG_BITS = 3

# ------------------------------------------------------------
# N_TOTAL (7.5.1.82)
# ------------------------------------------------------------
# Total number of balise(s) in the group
# Valori ammessi: 0..7  (0 = 1 balise, 7 = 8 balise)
# ------------------------------------------------------------

N_TOTAL_VALUES = {
    0: "1 balise in the group",
    1: "2 balises in the group",
    2: "3 balises in the group",
    3: "4 balises in the group",
    4: "5 balises in the group",
    5: "6 balises in the group",
    6: "7 balises in the group",
    7: "8 balises in the group",
}
N_TOTAL_BITS = 3

# ------------------------------------------------------------
# NC_CDDIFF (7.5.1.82.1)
# ------------------------------------------------------------
# Cant Deficiency SSP category
# Used together with V_DIFF to modify the international SSP
# Length: 4 bits
# ------------------------------------------------------------
NC_CDDIFF_VALUES = {
    0: "Specific SSP applicable to Cant Deficiency 80 mm",
    1: "Specific SSP applicable to Cant Deficiency 100 mm",
    2: "Specific SSP applicable to Cant Deficiency 130 mm",
    3: "Specific SSP applicable to Cant Deficiency 150 mm",
    4: "Specific SSP applicable to Cant Deficiency 165 mm",
    5: "Specific SSP applicable to Cant Deficiency 180 mm",
    6: "Specific SSP applicable to Cant Deficiency 210 mm",
    7: "Specific SSP applicable to Cant Deficiency 225 mm",
    8: "Specific SSP applicable to Cant Deficiency 245 mm",
    9: "Specific SSP applicable to Cant Deficiency 275 mm",
    10: "Specific SSP applicable to Cant Deficiency 300 mm",
    11: "Spare",
    12: "Spare",
    13: "Spare",
    14: "Spare",
    15: "Spare",
}
NC_CDDIFF_BITS = 4

# ------------------------------------------------------------
# NC_CDTRAIN (7.5.1.82.2)
# ------------------------------------------------------------
# Cant Deficiency Train Category
# Defines the Cant Deficiency category to which the train belongs
# Length: 4 bits
# ------------------------------------------------------------
NC_CDTRAIN_VALUES = {
    0: "Cant Deficiency 80 mm",
    1: "Cant Deficiency 100 mm",
    2: "Cant Deficiency 130 mm",
    3: "Cant Deficiency 150 mm",
    4: "Cant Deficiency 165 mm",
    5: "Cant Deficiency 180 mm",
    6: "Cant Deficiency 210 mm",
    7: "Cant Deficiency 225 mm",
    8: "Cant Deficiency 245 mm",
    9: "Cant Deficiency 275 mm",
    10: "Cant Deficiency 300 mm",
    11: "Spare",
    12: "Spare",
    13: "Spare",
    14: "Spare",
    15: "Spare",
}
NC_CDTRAIN_BITS = 4

# ------------------------------------------------------------
# NC_DIFF (7.5.1.83)
# ------------------------------------------------------------
# Other specific SSP category
# Used together with V_DIFF to modify the international SSP (V_STATIC)
# Length: 4 bits
# ------------------------------------------------------------

NC_DIFF_VALUES = {
    0: "Specific SSP applicable to freight train braked in 'P' position",
    1: "Specific SSP applicable to freight train braked in 'G' position",
    2: "Specific SSP applicable to passenger train",
    3: "Spare",
    4: "Spare",
    5: "Spare",
    6: "Spare",
    7: "Spare",
    8: "Spare",
    9: "Spare",
    10: "Spare",
    11: "Spare",
    12: "Spare",
    13: "Spare",
    14: "Spare",
    15: "Spare",
}
NC_DIFF_BITS = 4

# ------------------------------------------------------------
# NC_TRAIN (7.5.1.84)
# ------------------------------------------------------------
# Other International Train Category
# Each bit represents a train category.
# A train may belong to several categories simultaneously.
# Length: 15 bits
# -----------------------------------------------------------
NC_TRAIN_BITS = 15
# Bit masks for train categories
NC_TRAIN_FREIGHT_P = 0b000000000000001  # bit 0
NC_TRAIN_FREIGHT_G = 0b000000000000010  # bit 1
NC_TRAIN_PASSENGER = 0b000000000000100  # bit 2
NC_TRAIN_LABELS = {
    NC_TRAIN_FREIGHT_P: "Freight train braked in 'P' position",
    NC_TRAIN_FREIGHT_G: "Freight train braked in 'G' position",
    NC_TRAIN_PASSENGER: "Passenger train",
}
# Bits 3–14 are spare according to Subset-026

# ------------------------------------------------------------
# NID_BG (7.5.1.85)
# ------------------------------------------------------------
# Identity number of the balise group
# Length: 14 bits
# ------------------------------------------------------------
# Coded physical range
NID_BG_RANGE = (0, 16382)
# Special coded values
NID_BG_SPECIAL_VALUES = {
    16383: "Identity unknown (only to be used for Linking information)",
}
NID_BG_BITS = 14

# ------------------------------------------------------------
# NID_C (7.5.1.86)
# ------------------------------------------------------------
# Identity number of the country or region
# Length: 10 bits
# ------------------------------------------------------------
NID_C_RANGE = (0, 1023)
NID_C_BITS = 10

# ------------------------------------------------------------
# NID_CTRACTION (7.5.1.86.1)
# ------------------------------------------------------------
# Country identifier of the traction system
# Length: 10 bits
# ------------------------------------------------------------
NID_CTRACTION_RANGE = (0, 1023)
NID_CTRACTION_BITS = 10

# ------------------------------------------------------------
# NID_EM (7.5.1.87)
# ------------------------------------------------------------
# Emergency message identity
# Length: 4 bits
# ------------------------------------------------------------
NID_EM_RANGE = (0, 15)
NID_EM_BITS = 4

# ------------------------------------------------------------
# NID_ENGINE (7.5.1.88)
# ------------------------------------------------------------
# Onboard ETCS identity
# Length: 24 bits
# ------------------------------------------------------------
NID_ENGINE_RANGE = (0, 16_777_215)
NID_ENGINE_BITS = 24

# ------------------------------------------------------------
# NID_LOOP (7.5.1.89)
# ------------------------------------------------------------
# Identity number of the loop
# Length: 14 bits
# ------------------------------------------------------------
NID_LOOP_RANGE = (0, 16383)
NID_LOOP_BITS = 14

# ------------------------------------------------------------
# NID_LRBG (7.5.1.90)
# ------------------------------------------------------------
# Identity of last relevant balise group
# Composed of NID_C (10 bits) and NID_BG (14 bits)
# Length: 24 bits
# ------------------------------------------------------------

# Coded physical range
NID_LRBG_RANGE = (0, 16777214)
# Special coded values
NID_LRBG_SPECIAL_VALUES = {
    16777215: "Unknown",
}
NID_LRBG_BITS = 24


# ------------------------------------------------------------
# NID_LTRBG (7.5.1.90.1)
# ------------------------------------------------------------
# Identity of the level 2/3 transition balise group
# Composed of NID_C (10 bits) and NID_BG (14 bits)
# Length: 24 bits
# ------------------------------------------------------------
NID_LTRBG_RANGE = (0, 16_777_215)
NID_LTRBG_BITS = 24

# ------------------------------------------------------------
# NID_LX (7.5.1.90.2)
# ------------------------------------------------------------
# Identity number of the Level Crossing
# Length: 8 bits
# ------------------------------------------------------------
NID_LX_RANGE = (0, 255)
NID_LX_VALUES ={}
# Usage constraints (not code constraints):
# 0–126  : Reserved for non-RBC transmission (balise, loop, radio infill)
# 127–255: Reserved for RBC transmission
# Tutti gli altri valori a 7 bit (0..127 non già elencati)
# sono "Reserved for future use" e VALIDI secondo Subset
for v in range(0, 255):
    if v <= 126:
        NID_LX_VALUES[v] = {
            "Value": v,
            "label": "Reserved for non-RBC transmission (balise, loop, radio infill)",
            "valid": True,
        }
    else:
        NID_LX_VALUES[v] = {
            "Value": v,
            "label": "Reserved for RBC transmission",
            "valid": True,
        }
NID_LX_BITS = 8

# ------------------------------------------------------------
# NID_MESSAGE (7.5.1.91)
# ------------------------------------------------------------
# Message identifier
# Defined values refer to chapters 8.5.2 and 8.5.3
# Length: 8 bits
# ------------------------------------------------------------
NID_MESSAGE_RANGE = (0, 255)
NID_MESSAGE_BITS = 8

# ------------------------------------------------------------
# NID_MN (7.5.1.91.1)
# ------------------------------------------------------------
# Identity of Radio Network (GSM-R)
# Binary Coded Decimal (BCD)
# Length: 24 bits (6 digits)
# ------------------------------------------------------------
NID_MN_RANGE = (0, 999_999)
NID_MN_BITS = 24
# BCD-specific rules:
# - Digits A–E: Not used
# - Digit F   : Indicates no digit (number shorter than 6 digits)

# ------------------------------------------------------------
# NID_OPERATIONAL (7.5.1.92)
# ------------------------------------------------------------
# Train Running Number
# Binary Coded Decimal (BCD)
# Length: 32 bits (8 digits)
# ------------------------------------------------------------
NID_OPERATIONAL_RANGE = (0, 99_999_999)
NID_OPERATIONAL_BITS = 32
# BCD rules:
# - Digits A–E: Not used
# - Digit F   : Indicates no digit (number shorter than 8 digits)
# - FFFFFFFF  : Spare

# ------------------------------------------------------------
# NID_PACKET (7.5.1.93)
# ------------------------------------------------------------
# Packet identifier
# Defined packet numbers refer to chapter 7.4.1
# Length: 8 bits
# ------------------------------------------------------------
NID_PACKET_RANGE = (0, 255)
NID_PACKET_BITS = 8

# ------------------------------------------------------------
# NID_PRVLRBG (7.5.1.94)
# ------------------------------------------------------------
# Identity of previous last relevant balise group
# Composed of NID_C (10 bits) and NID_BG (14 bits)
# Length: 24 bits
# ------------------------------------------------------------
NID_PRVLRBG_RANGE = (0, 16_777_214)
NID_PRVLRBG_SPECIAL_VALUES = {
    16_777_215: "Unknown",
}
NID_PRVLRBG_BITS = 24

# ------------------------------------------------------------
# NID_RADIO (7.5.1.95)
# ------------------------------------------------------------
# Radio subscriber number (GSM-R)
# Binary Coded Decimal (BCD)
# Length: 64 bits (16 digits)
# ------------------------------------------------------------
NID_RADIO_RANGE = (0, 99_999_999_999_999_9)
NID_RADIO_BITS = 64
# BCD rules:
# - Digits A–E: Not used
# - Digit F   : Indicates no digit
# - FFFFFFFFFFFFFFFF : Use short number stored onboard

# ------------------------------------------------------------
# NID_RBC (7.5.1.96)
# ------------------------------------------------------------
# RBC ETCS identity number
# Composed with NID_C to form the complete RBC identity
# Length: 14 bits
# ------------------------------------------------------------
# Coded physical range
NID_RBC_RANGE = (0, 16382)
# Special coded values
NID_RBC_SPECIAL_VALUES = {
    16383: "Contact last known RBC",
}
NID_RBC_BITS = 14

# ------------------------------------------------------------
# NID_RIU (7.5.1.97)
# ------------------------------------------------------------
# Radio Infill Unit identity number
# Composed with NID_C to form the complete RIU identity
# Length: 14 bits
# ------------------------------------------------------------
NID_RIU_RANGE = (0, 16383)
NID_RIU_BITS = 14

# ------------------------------------------------------------
# NID_NTC (7.5.1.98)
# ------------------------------------------------------------
# National System identity
# Length: 8 bits
# ------------------------------------------------------------
NID_NTC_RANGE = (0, 255)
NID_NTC_BITS = 8

# ------------------------------------------------------------
# NID_TEXTMESSAGE (7.5.1.98.1)
# ------------------------------------------------------------
# Text message identifier
# Length: 8 bits
# ------------------------------------------------------------
NID_TEXTMESSAGE_RANGE = (0, 255)
NID_TEXTMESSAGE_BITS = 8

# ------------------------------------------------------------
# NID_TSR (7.5.1.99)
# ------------------------------------------------------------
# Identity number of Temporary Speed Restriction
# Length: 8 bits
# ------------------------------------------------------------
NID_TSR_RANGE = (0, 255)
NID_TSR_VALUES={}
# Usage constraints / special coded values:
# 0–126  : Reserved for non-RBC transmission (balise, loop, radio infill)
# 127–254: Reserved for RBC transmission
# 255    : Non-revocable speed restriction (all transmission media)
for v in range(0, 255):
    if v <= 126:
        NID_TSR_VALUES[v] = {
            "Value": v,
            "label": "Reserved for non-RBC transmission (balise, loop, radio infill)",
            "valid": True,
        }
    elif v <= 254:
         NID_TSR_VALUES[v] = {
            "Value": v,
            "label": "Reserved for RBC transmission",
            "valid": True,
        }
    else:        
        NID_TSR_VALUES[v] = {
            "Value": v,
            "label": "Non-revocable speed restriction (all transmission media)",
            "valid": True,
        }
NID_TSR_BITS = 8

# ------------------------------------------------------------
# NID_VBCMK (7.5.1.99.1)
# ------------------------------------------------------------
# Marker for Virtual Balise Cover
# Length: 6 bits
# ------------------------------------------------------------
NID_VBCMK_RANGE = (0, 63)
NID_VBCMK_BITS = 6

# ------------------------------------------------------------
# NID_XUSER (7.5.1.100)
# ------------------------------------------------------------
# Identity of user system
# Length: 9 bits
# ------------------------------------------------------------
NID_XUSER_RANGE = (0, 511)
NID_XUSER_BITS = 9

# ------------------------------------------------------------
# Q_ASPECT (7.5.1.101)
# ------------------------------------------------------------
# Aspect of "danger for shunting" signal
# Length: 1 bit
# ------------------------------------------------------------
Q_ASPECT_VALUES = {
    0: "Stop in SH mode",
    1: "Go in SH mode",
}
Q_ASPECT_BITS = 1

# ------------------------------------------------------------
# Q_CONF_TEXTDISPLAY (7.5.1.101.1)
# ------------------------------------------------------------
# Qualifier for text confirmation versus end of text display
# Length: 1 bit
# ------------------------------------------------------------
Q_CONF_TEXTDISPLAY_VALUES = {
    0: "Driver acknowledgement always ends the text display",
    1: "Driver acknowledgement is an additional condition to end the display",
}
Q_CONF_TEXTDISPLAY_BITS = 1

# ------------------------------------------------------------
# Q_DANGERPOINT (7.5.1.102)
# ------------------------------------------------------------
# Qualifier for danger point description
# Length: 1 bit
# ------------------------------------------------------------
Q_DANGERPOINT_VALUES = {
    0: "No danger point information",
    1: "Danger point information to follow",
}
Q_DANGERPOINT_BITS = 1

# ------------------------------------------------------------
# Q_DIFF (7.5.1.102.1)
# ------------------------------------------------------------
# Qualifier for specific SSP categories
# Length: 2 bits
# ------------------------------------------------------------
Q_DIFF_VALUES = {
    0: "Cant Deficiency specific category",
    1: "Other specific category (replaces the Cant Deficiency SSP)",
    2: "Other specific category (does not replace the Cant Deficiency SSP)",
    3: "Spare",
}
Q_DIFF_BITS = 2

# ------------------------------------------------------------
# Q_DIR (7.5.1.103)
# ------------------------------------------------------------
# Validity direction of transmitted data
# Length: 2 bits
# ------------------------------------------------------------
Q_DIR_VALUES = {
    0b00: "Reverse",
    0b01: "Nominal",
    0b10: "Both directions",
    0b11: "Spare",
}
Q_DIR_BITS = 2

# ------------------------------------------------------------
# Q_DIRLRBG (7.5.1.104)
# ------------------------------------------------------------
# Orientation of the train in relation to the direction of the LRBG
# Length: 2 bits
# ------------------------------------------------------------
Q_DIRLRBG_VALUES = {
    0: "Reverse",
    1: "Nominal",
    2: "Unknown",
    3: "Spare",
}
Q_DIRLRBG_BITS = 2

# ------------------------------------------------------------
# Q_DIRTRAIN (7.5.1.105)
# ------------------------------------------------------------
# Direction of train movement in relation to the LRBG orientation
# Length: 2 bits
# ------------------------------------------------------------
Q_DIRTRAIN_VALUES = {
    0: "Reverse",
    1: "Nominal",
    2: "Unknown",
    3: "Spare",
}
Q_DIRTRAIN_BITS = 2

# ------------------------------------------------------------
# Q_DLRBG (7.5.1.106)
# ------------------------------------------------------------
# Qualifier telling on which side of the LRBG the estimated front end is
# Length: 2 bits
# ------------------------------------------------------------
Q_DLRBG_VALUES = {
    0: "Reverse",
    1: "Nominal",
    2: "Unknown",
    3: "Spare",
}
Q_DLRBG_BITS = 2

# ------------------------------------------------------------
# Q_EMERGENCYSTOP (7.5.1.107)
# ------------------------------------------------------------
# Qualifier for emergency stop acknowledgement
# Length: 2 bits
# ------------------------------------------------------------
Q_EMERGENCYSTOP_VALUES = {
    0: "Conditional Emergency Stop accepted, with update of current EOA/LOA",
    1: "Conditional Emergency Stop accepted, without update of current EOA/LOA",
    2: "Not relevant (Unconditional Emergency Stop)",
    3: "Conditional Emergency Stop rejected (train has passed the stop location)",
}
Q_EMERGENCYSTOP_BITS = 2

# ------------------------------------------------------------
# Q_ENDTIMER (7.5.1.108)
# ------------------------------------------------------------
# Qualifier for end section timer information
# Length: 1 bit
# ------------------------------------------------------------
Q_ENDTIMER_VALUES = {
    0: "No end section timer information",
    1: "End section timer information to follow",
}
Q_ENDTIMER_BITS = 1

# ------------------------------------------------------------
# Q_FRONT (7.5.1.109)
# ------------------------------------------------------------
# Qualifier for validity and point of profile element
# Length: 1 bit
# ------------------------------------------------------------
Q_FRONT_VALUES = {
    0: "Train length delay on validity end point of profile element",
    1: "No train length delay on validity end point of profile element",
}
Q_FRONT_BITS = 1

# ------------------------------------------------------------
# Q_GDIR (7.5.1.110)
# ------------------------------------------------------------
# Qualifier for gradient slope
# Length: 1 bit
# ------------------------------------------------------------
Q_GDIR_VALUES = {
    0: "Downhill",
    1: "Uphill",
}
Q_GDIR_BITS = 1

# ------------------------------------------------------------
# Q_INFILL (7.5.1.111)
# ------------------------------------------------------------
# Qualifier to indicate whether the train is entering or exiting
# the radio infill area
# Length: 1 bit
# ------------------------------------------------------------
Q_INFILL_VALUES = {
    0: "Enter the radio infill area",
    1: "Exit the radio infill area",
}
Q_INFILL_BITS = 1

# ------------------------------------------------------------
# Q_LENGTH (7.5.1.112)
# ------------------------------------------------------------
# Qualifier for train integrity status
# Length: 2 bits
# ------------------------------------------------------------
Q_LENGTH_VALUES = {
    0: "No train integrity information available",
    1: "Train integrity confirmed by integrity monitoring device",
    2: "Train integrity confirmed by driver",
    3: "Train integrity lost",
}
Q_LENGTH_BITS = 2

# ------------------------------------------------------------
# Q_LGTLOC (7.5.1.113)
# ------------------------------------------------------------
# Qualifier for the specified report location
# Length: 1 bit
# ------------------------------------------------------------
Q_LGTLOC_VALUES = {
    0: "Min safe rear end",
    1: "Max safe front end",
}
Q_LGTLOC_BITS = 1

# ------------------------------------------------------------
# Q_LINK (7.5.1.114)
# ------------------------------------------------------------
# Link qualifier
# Length: 1 bit
# -----------------------------------------------------------
Q_LINK_VALUES = {
    0: "Unlinked",
    1: "Linked",
}
Q_LINK_BITS = 1

# ------------------------------------------------------------
# Q_LOCACC (7.5.1.115)
# ------------------------------------------------------------
# Accuracy of the balise location (absolute value)
# Length: 6 bits
# Resolution: 1 m
# ------------------------------------------------------------
Q_LOCACC_RANGE = (0, 63)
Q_LOCACC_BITS = 6
Q_LOCACC_UNIT = "m"


# ------------------------------------------------------------
# Q_LINKORIENTATION (7.5.1.116)
# ------------------------------------------------------------
# Qualifier for the direction of the linked balise group
# Length: 1 bit
# ------------------------------------------------------------
Q_LINKORIENTATION_VALUES = {
    0: "Reverse direction",
    1: "Nominal direction",
}
Q_LINKORIENTATION_BITS = 1

# ------------------------------------------------------------
# Q_LINKREACTION (7.5.1.117)
# ------------------------------------------------------------
# Qualifier for the linking reaction
# Length: 2 bits
# ------------------------------------------------------------
Q_LINKREACTION_VALUES = {
    0b00: "Train trip",
    0b01: "Apply service brake",
    0b10: "No reaction",
    0b11: "Spare",
}
Q_LINKREACTION_BITS = 2

# ------------------------------------------------------------
# Q_LOOPDIR (7.5.1.118)
# ------------------------------------------------------------
# Qualifier to indicate the direction of the loop
# Relative to the EOLM direction
# Length: 1 bit
# ------------------------------------------------------------
Q_LOOPDIR_VALUES = {
    0: "Opposite direction",
    1: "Same direction",
}
Q_LOOPDIR_BITS = 1

# ------------------------------------------------------------
# Q_LSSMA (7.5.1.118.0)
# ------------------------------------------------------------
# Qualifier for the LSSMA display
# Length: 1 bit
# ------------------------------------------------------------
Q_LSSMA_VALUES = {
    0: "Toggle off",
    1: "Toggle on",
}
Q_LSSMA_BITS = 1

# ------------------------------------------------------------
# Q_LXSTATUS (7.5.1.118.1)
# ------------------------------------------------------------
# LX protection status
# Length: 1 bit
# ------------------------------------------------------------
Q_LXSTATUS_VALUES = {
    0: "LX is protected",
    1: "LX is not protected",
}
Q_LXSTATUS_BITS = 1

# ------------------------------------------------------------
#  Q_MAMODE (7.5.1.118.2)
# ------------------------------------------------------------
# LX protection status
# Length: 1 bit
# ------------------------------------------------------------
Q_MAMODE_VALUES = {
    0: "derive the SvL from the MA",
    1: "beginning of mode profile to be considered as the SvL ",
}
Q_MAMODE_BITS = 1

# ------------------------------------------------------------
# Q_MARQSTREASON (7.5.1.118.3)
# ------------------------------------------------------------
# Reason for MA request sent
# Bitset field: multiple reasons may apply simultaneously
# Length: 5 bits
# ------------------------------------------------------------

Q_MARQSTREASON_BITS = 5
Q_MARQSTREASON_START_BY_DRIVER = 0b00001  # bit 0
Q_MARQSTREASON_TIME_TO_PERTURBATION = 0b00010  # bit 1
Q_MARQSTREASON_TIME_TO_TIMER_EXPIRY = 0b00100  # bit 2
Q_MARQSTREASON_TRACK_DESC_DELETED = 0b01000  # bit 3
Q_MARQSTREASON_TAF_LEVEL_TRANSITION = 0b10000  # bit 4
Q_MARQSTREASON_LABELS = {
    Q_MARQSTREASON_START_BY_DRIVER: "Start selected by driver",
    Q_MARQSTREASON_TIME_TO_PERTURBATION: "Time before reaching the perturbation location",
    Q_MARQSTREASON_TIME_TO_TIMER_EXPIRY: "Time before section timer / LOA speed timer expiry",
    Q_MARQSTREASON_TRACK_DESC_DELETED: "Track description deleted",
    Q_MARQSTREASON_TAF_LEVEL_TRANSITION: "TAF up to level 2/3 transition location",
}

# ------------------------------------------------------------
# Q_MEDIA (7.5.1.119)
# ------------------------------------------------------------
# Qualifier to indicate the type of media
# Length: 1 bit
# ------------------------------------------------------------
Q_MEDIA_VALUES = {
    0: "Balise",
    1: "Loop",
}
Q_MEDIA_BITS = 1

# ------------------------------------------------------------
# Q_MPOSITION (7.5.1.120)
# ------------------------------------------------------------
# Qualifier for track kilometre direction
# Length: 1 bit
# ------------------------------------------------------------
Q_MPOSITION_VALUES = {
    0: "Opposite (counting downwards in nominal direction)",
    1: "Same (counting upwards in nominal direction)",
}
Q_MPOSITION_BITS = 1

# ------------------------------------------------------------
# Q_NEWCOUNTRY (7.5.1.121)
# ------------------------------------------------------------
# New Country Qualifier
# Length: 1 bit
# ------------------------------------------------------------
Q_NEWCOUNTRY_VALUES = {
    0: "Same country / railway administration, no NID_C follows",
    1: "Not the same country / railway administration, NID_C follows",
}
Q_NEWCOUNTRY_BITS = 1

# ------------------------------------------------------------
# Q_NVDRIVER_ADHES (7.5.1.122)
# ------------------------------------------------------------
# Qualifier for the modification of trackside adhesion factor by driver
# This variable is part of the National Values.
# Length: 1 bit
# ------------------------------------------------------------
Q_NVDRIVER_ADHES_VALUES = {
    0: "Not allowed",
    1: "Allowed",
}
Q_NVDRIVER_ADHES_BITS = 1

# ------------------------------------------------------------
# Q_NVEMRRLS (7.5.1.123)
# ------------------------------------------------------------
# Qualifier for Emergency Brake Release
# This variable is part of the National Values.
# Length: 1 bit
# ------------------------------------------------------------
Q_NVEMRRLS_VALUES = {
    0: "Revoke emergency brake command at standstill",
    1: "Revoke emergency brake command when permitted speed supervision limit is no longer exceeded",
}
Q_NVEMRRLS_BITS = 1

# ------------------------------------------------------------
# Q_NVGUIPERM (7.5.1.123.1)
# ------------------------------------------------------------
# Permission to use the guidance curve
# This variable is part of the National Values.
# Length: 1 bit
# ------------------------------------------------------------
Q_NVGUPERM_VALUES = {
    0: "No",
    1: "Yes",
}
Q_NVGUPERM_BITS = 1

# ------------------------------------------------------------
# Q_NVINHSMICPERM (7.5.1.123.2)
# ------------------------------------------------------------
# Permission to inhibit the compensation of speed measurement inaccuracy
# This variable is part of the National Values.
# Length: 1 bit
# ------------------------------------------------------------
Q_NVINHSMICPERM_VALUES = {
    0: "No",
    1: "Yes",
}
Q_NVINHSMICPERM_BITS = 1

# ------------------------------------------------------------
# Q_NVKINT (7.5.1.123.3)
# ------------------------------------------------------------
# Qualifier for integrated correction factors
# This variable is part of the National Values.
# Length: 1 bit
# ------------------------------------------------------------
Q_NVKINT_VALUES = {
    0: "No integrated correction factors follow",
    1: "Integrated correction factors follow",
}
Q_NVKINT_BITS = 1

# ------------------------------------------------------------
# Q_NVKINTSET (7.5.1.123.4)
# ------------------------------------------------------------
# Type of Kv_int set
# This variable is part of the National Values.
# Length: 2 bits
# ------------------------------------------------------------
Q_NVKINTSET_VALUES = {
    0b00: "Freight trains",
    0b01: "Conventional passenger trains",
    0b10: "Spare",
    0b11: "Spare",
}
Q_NVKINTSET_BITS = 2

# ------------------------------------------------------------
# Q_NVLOCACC (7.5.1.123.5)
# ------------------------------------------------------------
# Default accuracy of the balise location (absolute value)
# This variable is part of the National Values.
# Length: 6 bits
# Resolution: 1 m
# ------------------------------------------------------------
Q_NVLOCACC_RANGE = (0, 63)
Q_NVLOCACC_BITS = 6
Q_NVLOCACC_UNIT = "m"

# ------------------------------------------------------------
#  Q_NVSBFBPERM (7.5.1.123.6)
# ------------------------------------------------------------
# Permission to use the service brake feedback
# This variable is part of the National Values.
# Length: 1 bit
# ------------------------------------------------------------
Q_NVSFBPERM_VALUES = {
    0: "No",
    1: "Yes",
}
Q_NVSFBPERM_BITS = 1

# ------------------------------------------------------------
# Q_NVSBTSPERM (7.5.1.124)
# ------------------------------------------------------------
# Permission to use service brake in target speed monitoring
# This variable is part of the National Values.
# Length: 1 bit
# ------------------------------------------------------------
Q_NVSBTSPERM_VALUES = {
    0: "No",
    1: "Yes",
}
Q_NVSBTSPERM_BITS = 1

# ------------------------------------------------------------
# Q_ORIENTATION (7.5.1.125)
# ------------------------------------------------------------
# Co-ordinate system assigned to a single balise group
# Length: 1 bit
# ------------------------------------------------------------
Q_ORIENTATION_VALUES = {
    0: "Reverse",
    1: "Nominal",
}
Q_ORIENTATION_BITS = 1

# ------------------------------------------------------------
# Q_OVERLAP (7.5.1.126)
# ------------------------------------------------------------
# Qualifier to tell whether there is an overlap
# Length: 1 bit
# ------------------------------------------------------------
Q_OVERLAP_VALUES = {
    0: "No overlap information",
    1: "Overlap information to follow",
}
Q_OVERLAP_BITS = 1

# ------------------------------------------------------------
# Q_PBDSR (7.5.1.126.1)
# ------------------------------------------------------------
# Qualifier for Permitted Braking Distance
# Length: 1 bit
# ------------------------------------------------------------
Q_PBDSR_VALUES = {
    0: "Emergency Brake intervention requested",
    1: "Service Brake intervention requested",
}
Q_PBDSR_BITS = 1

# ------------------------------------------------------------
# Q_PLATFORM (7.5.1.126.2)
# ------------------------------------------------------------
# Platform position relative to authorised movement
# Length: 2 bits
# ------------------------------------------------------------
Q_PLATFORM_VALUES = {
    0b00: "Platform on left side",
    0b01: "Platform on right side",
    0b10: "Platform on both sides",
    0b11: "Spare",
}
Q_PLATFORM_BITS = 2

# ------------------------------------------------------------
# Q_RBC (7.5.1.127)
# ------------------------------------------------------------
# Qualifier for communication session order with RBC
# Length: 1 bit
# ------------------------------------------------------------
Q_RBC_VALUES = {
    0: "Terminate communication session",
    1: "Establish communication session",
}
Q_RBC_BITS = 1

# ------------------------------------------------------------
# Q_RIU (7.5.1.128)
# ------------------------------------------------------------
# Qualifier for communication session order with RIU
# Length: 1 bit
# ------------------------------------------------------------
Q_RIU_VALUES = {
    0: "Terminate communication session",
    1: "Establish communication session",
}
Q_RIU_BITS = 1


# ------------------------------------------------------------
# Q_SCALE (7.5.1.129)
# ------------------------------------------------------------
# Qualifier for the distance scale
# Length: 2 bits
# ------------------------------------------------------------
Q_SCALE_VALUES = {
    0: "10 cm scale",
    1: "1 m scale",
    2: "10 m scale",
    3: "Spare",
}
Q_SCALE_BITS = 2

# ------------------------------------------------------------
# Q_SECTIONTIMER (7.5.1.130)
# ------------------------------------------------------------
# Qualifier to indicate whether there is a Section Time-Out
# Length: 1 bit
# ------------------------------------------------------------
Q_SECTIONTIMER_VALUES = {
    0: "No Section Timer information",
    1: "Section Timer information to follow",
}
Q_SECTIONTIMER_BITS = 1

# ------------------------------------------------------------
# Q_SLEEPSESSION (7.5.1.131)
# ------------------------------------------------------------
# Session management for sleeping equipment
# Length: 1 bit
# ------------------------------------------------------------
Q_SLEEPSESSION_VALUES = {
    0: "Do not execute session establishment",
    1: "Execute session establishment",
}
Q_SLEEPSESSION_BITS = 1

# ------------------------------------------------------------
# Q_SRSTOP (7.5.1.132)
# ------------------------------------------------------------
# Stop in Staff Responsible information
# Length: 1 bit
# ------------------------------------------------------------
Q_SRSTOP_VALUES = {
    0: "Stop in SR mode",
    1: "Go in SR mode",
}
Q_SRSTOP_BITS = 1

# ------------------------------------------------------------
# Q_SSCODE (7.5.1.133)
# ------------------------------------------------------------
# Spread Spectrum Code for Euroloop
# Length: 4 bits
# ------------------------------------------------------------

Q_SSCODE_VALUES = {
    0: "Spread Spectrum Code 0",
    1: "Spread Spectrum Code 1",
    2: "Spread Spectrum Code 2",
    3: "Spread Spectrum Code 3",
    4: "Spread Spectrum Code 4",
    5: "Spread Spectrum Code 5",
    6: "Spread Spectrum Code 6",
    7: "Spread Spectrum Code 7",
    8: "Spread Spectrum Code 8",
    9: "Spread Spectrum Code 9",
    10: "Spread Spectrum Code 10",
    11: "Spread Spectrum Code 11",
    12: "Spread Spectrum Code 12",
    13: "Spread Spectrum Code 13",
    14: "Spread Spectrum Code 14",
    15: "Code reserved for test purposes",
}

Q_SSCODE_BITS = 4

# ------------------------------------------------------------
# Q_STATUS (7.5.1.134)
# ------------------------------------------------------------
# Status of SoM position report
# Length: 2 bits
# ------------------------------------------------------------
Q_STATUS_VALUES = {
    0b00: "Invalid",
    0b01: "Valid",
    0b10: "Unknown",
    0b11: "Spare",
}
Q_STATUS_BITS = 2

# ------------------------------------------------------------
# Q_STOPLX (7.5.1.134.1)
# ------------------------------------------------------------
# Qualifier for stopping in rear of the LX
# Length: 1 bit
# ------------------------------------------------------------
Q_STOPLX_VALUES = {
    0: "No stop required",
    1: "Stop required",
}
Q_STOPLX_BITS = 1

# ------------------------------------------------------------
# Q_SUITABILITY (7.5.1.135)
# ------------------------------------------------------------
# Type of route suitability data
# Length: 2 bits
# ------------------------------------------------------------
Q_SUITABILITY_VALUES = {
    0b00: "Loading gauge",
    0b01: "Maximum axle load",
    0b10: "Traction system",
    0b11: "Spare",
}
Q_SUITABILITY_BITS = 2

# ------------------------------------------------------------
# Q_TEXT (7.5.1.136)
# ------------------------------------------------------------
# Fixed message to be displayed
# Length: 8 bits
# ------------------------------------------------------------
Q_TEXT_VALUES = {
    0: "Level crossing not protected",
    1: "Acknowledgement",
    # 2–255 Spare
}
Q_TEXT_BITS = 8

# ------------------------------------------------------------
# Q_TEXTCLASS (7.5.1.137)
# ------------------------------------------------------------
# Class of message to be displayed
# Length: 2 bits
# ------------------------------------------------------------
Q_TEXTCLASS_VALUES = {
    0b00: "Auxiliary information",
    0b01: "Important information",
    0b10: "Spare",
    0b11: "Spare",
}
Q_TEXTCLASS_BITS = 2

# ------------------------------------------------------------
# Q_TEXTCONFIRM (7.5.1.138)
# ------------------------------------------------------------
# Qualifier for text confirmation
# Length: 2 bits
# ------------------------------------------------------------
Q_TEXTCONFIRM_VALUES = {
    0b00: "No confirmation required",
    0b01: "Confirmation required",
    0b10: (
        "Confirmation required; apply service brake when display condition is fulfilled, "
        "unless already acknowledged by the driver"
    ),
    0b11: (
        "Confirmation required; apply emergency brake when display condition is fulfilled, "
        "unless already acknowledged by the driver"
    ),
}
Q_TEXTCONFIRM_BITS = 2

# ------------------------------------------------------------
# Q_TEXTDISPLAY (7.5.1.139)
# ------------------------------------------------------------
# Qualifier for the combination of text message events
# Length: 1 bit
# ------------------------------------------------------------
Q_TEXTDISPLAY_VALUES = {
    0: "Display as soon as / until one of the events is fulfilled",
    1: "Display as soon as / until all events are fulfilled",
}
Q_TEXTDISPLAY_BITS = 1

# ------------------------------------------------------------
# Q_TEXTREPORT (7.5.1.140)
# ------------------------------------------------------------
# Qualifier for reporting acknowledgement of text by driver
# Length: 1 bit
# ------------------------------------------------------------
Q_TEXTREPORT_VALUES = {
    0: "No driver acknowledgement report required",
    1: "Driver acknowledgement report required",
}
Q_TEXTREPORT_BITS = 1

# ------------------------------------------------------------
# Q_TRACKINIT (7.5.1.141)
# ------------------------------------------------------------
# Qualifier for resuming the initial states of the related track description
# Length: 1 bit
# ------------------------------------------------------------
Q_TRACKINIT_VALUES = {
    0: "No initial states to be resumed, profile to follow",
    1: "Empty profile, initial states to be resumed",
}
Q_TRACKINIT_BITS = 1

# ------------------------------------------------------------
# Q_UPDOWN (7.5.1.142)
# ------------------------------------------------------------
# Balise telegram transmission direction
# Length: 1 bit
# ------------------------------------------------------------
Q_UPDOWN_VALUES = {
    0: "Downlink telegram",
    1: "Uplink telegram",
}
Q_UPDOWN_BITS = 1

# ------------------------------------------------------------
# Q_VBCO (7.5.1.142.1)
# ------------------------------------------------------------
# Qualifier for Virtual Balise Cover order
# Length: 1 bit
# ------------------------------------------------------------
Q_VBCO_VALUES = {
    0: "Remove the Virtual Balise Cover",
    1: "Set the Virtual Balise Cover",
}
Q_VBCO_BITS = 1

 # ------------------------------------------------------------
# T_CYCLOC (7.5.1.143)
# ------------------------------------------------------------
# Time interval between two position reports sent by the train
# Length: 8 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_CYCLOC_RANGE = (0, 254)
T_CYCLOC_SPECIAL_VALUES = {
    255: "Infinity (no cyclic position reporting)",
}
T_CYCLOC_BITS = 8
T_CYCLOC_UNIT = "s"   

# ------------------------------------------------------------
# T_CYCRQST (7.5.1.144)
# ------------------------------------------------------------
# Time between two cyclic requests for a Movement Authority
# Length: 8 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_CYCRQST_RANGE = (0, 254)
T_CYCRQST_SPECIAL_VALUES = {
    255: "No repetition",
}
T_CYCRQST_BITS = 8
T_CYCRQST_UNIT = "s"

# ------------------------------------------------------------
# T_LSSMA (7.5.1.144.1)
# ------------------------------------------------------------
# Delay to toggle on the LSSMA display
# Length: 8 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_LSSMA_RANGE = (0, 255)
T_LSSMA_BITS = 8
T_LSSMA_UNIT = "s"

# ------------------------------------------------------------
# T_ENDTIMER (7.5.1.145)
# ------------------------------------------------------------
# Validity time for the End section in the MA
# Length: 10 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_ENDTIMER_RANGE = (0, 1022)
T_ENDTIMER_SPECIAL_VALUES = {
    1023: "Infinity",
}
T_ENDTIMER_BITS = 10
T_ENDTIMER_UNIT = "s"

# ------------------------------------------------------------
# T_EMA (7.5.1.146)
# ------------------------------------------------------------
# Validity time for the target speed at the End of Movement Authority
# Length: 10 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_EMA_RANGE = (0, 1022)
T_EMA_SPECIAL_VALUES = {
    1023: "Infinity",
}
T_EMA_BITS = 10
T_EMA_UNIT = "s"

# ------------------------------------------------------------
# T_MAR (7.5.1.147)
# ------------------------------------------------------------
# Time before reaching the perturbation location
# Length: 8 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_MAR_RANGE = (0, 254)
T_MAR_SPECIAL_VALUES = {
    255: "No MA request triggering with regards to this function",
}
T_MAR_BITS = 8
T_MAR_UNIT = "s"

# ------------------------------------------------------------
# T_NVCONTACT (7.5.1.148)
# ------------------------------------------------------------
# Maximum time without receiving a "safe" message
# This variable is part of the National Values.
# Length: 8 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_NVCONTACT_RANGE = (0, 254)
T_NVCONTACT_SPECIAL_VALUES = {
    255: "Infinity",
}
T_NVCONTACT_BITS = 8
T_NVCONTACT_UNIT = "s"

# ------------------------------------------------------------
# T_NVOVTRP (7.5.1.149)
# ------------------------------------------------------------
# Maximum time for overriding the train trip
# This variable is part of the National Values.
# Length: 8 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_NVOTRP_RANGE = (0, 255)
T_NVOTRP_BITS = 8
T_NVOTRP_UNIT = "s"

# ------------------------------------------------------------
# T_OL (7.5.1.150)
# ------------------------------------------------------------
# Overlap validity time
# Length: 10 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_OL_RANGE = (0, 1022)
T_OL_SPECIAL_VALUES = {
    1023: "Infinity",
}
T_OL_BITS = 10
T_OL_UNIT = "s"

# ------------------------------------------------------------
# T_SECTIONTIMER (7.5.1.151)
# ------------------------------------------------------------
# Validity time of a section in the Movement Authority
# Length: 10 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_SECTIONTIMER_RANGE = (0, 1022)
T_SECTIONTIMER_SPECIAL_VALUES = {
    1023: "Infinity",
}
T_SECTIONTIMER_BITS = 10
T_SECTIONTIMER_UNIT = "s"

# ------------------------------------------------------------
# T_TEXTDISPLAY (7.5.1.152)
# ------------------------------------------------------------
# Duration for which a text shall be displayed
# Length: 10 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_TEXTDISPLAY_RANGE = (0, 1022)
T_TEXTDISPLAY_SPECIAL_VALUES = {
    1023: "Display of text not limited by time",
}
T_TEXTDISPLAY_BITS = 10
T_TEXTDISPLAY_UNIT = "s"

# ------------------------------------------------------------
# T_TIMEOUTRQST (7.5.1.153)
# ------------------------------------------------------------
# Time before any section timer expires or LOA speed timer expires
# Length: 10 bits
# Resolution: 1 s
# ------------------------------------------------------------
T_TIMEOUTRQST_RANGE = (0, 1022)
T_TIMEOUTRQST_SPECIAL_VALUES = {
    1023: "No MA request triggering with regards to this function",
}
T_TIMEOUTRQST_BITS = 10
T_TIMEOUTRQST_UNIT = "s"

# ------------------------------------------------------------
# T_TRAIN (7.5.1.154)
# ------------------------------------------------------------
# Trainborne clock
# Time according to trainborne clock at which the message is sent
# Length: 32 bits
# Resolution: 10 ms
# ------------------------------------------------------------
# Coded physical range
T_TRAIN_RANGE = (0, 4_294_672_94)  # in units of 10 ms
# Special coded values
T_TRAIN_SPECIAL_VALUES = {
    4_294_967_295: "Unknown",
}
T_TRAIN_BITS = 32
T_TRAIN_RESOLUTION = 0.01  # seconds (10 ms)
T_TRAIN_UNIT = "s"

# ------------------------------------------------------------
# T_VBC (7.5.1.154.1)
# ------------------------------------------------------------
# VBC validity period
# Length: 8 bits
# Resolution: 1 day
# ------------------------------------------------------------
T_VBC_RANGE = (0, 255)
T_VBC_BITS = 8
T_VBC_UNIT = "day"

# ------------------------------------------------------------
# V_AXLELOAD (7.5.1.155)
# ------------------------------------------------------------
# Speed restriction related to axle load
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_AXLELOAD_RANGE = (0, 120)
# Reserved coded values
# 121–127: Spare
V_AXLELOAD_BITS = 7
V_AXLELOAD_RESOLUTION = 5  # km/h
V_AXLELOAD_UNIT = "km/h"

# ------------------------------------------------------------
# V_DIFF (7.5.1.156)
# ------------------------------------------------------------
# Absolute positive speed associated to a train category
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_DIFF_RANGE = (0, 120)
# Reserved coded values
# 121–127: Spare
V_DIFF_BITS = 7
V_DIFF_RESOLUTION = 5  # km/h
V_DIFF_UNIT = "km/h"

# ------------------------------------------------------------
# V_EMA (7.5.1.157)
# ------------------------------------------------------------
# Permitted speed at the End of Movement Authority
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_EMA_RANGE = (0, 120)
# Reserved coded values
# 121–127: Spare
V_EMA_BITS = 7
V_EMA_RESOLUTION = 5  # km/h
V_EMA_UNIT = "km/h"

# ------------------------------------------------------------
# V_LX (7.5.1.157.1)
# ------------------------------------------------------------
# Permitted speed for the LX speed restriction
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_LX_RANGE = (0, 120)
# Reserved coded values
# 121–127: Spare
V_LX_BITS = 7
V_LX_RESOLUTION = 5  # km/h
V_LX_UNIT = "km/h"

# ------------------------------------------------------------
# V_MAIN (7.5.1.158)
# ------------------------------------------------------------
# Signalling related speed restriction
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_MAIN_RANGE = (0, 120)
# Reserved coded values
# 121–127: Spare
V_MAIN_SPECIAL_VALUES = {
    0: "Trip order",
}
V_MAIN_BITS = 7
V_MAIN_RESOLUTION = 5  # km/h
V_MAIN_UNIT = "km/h"

# ------------------------------------------------------------
# V_MAMODE (7.5.1.159)
# ------------------------------------------------------------
# Required mode related speed
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_MAMODE_RANGE = (0, 120)
V_MAMODE_SPECIAL_VALUES = {
    127: "Use the national speed value of the required mode",
}
# Reserved coded values
# 121–126: Spare
V_MAMODE_BITS = 7
V_MAMODE_RESOLUTION = 5  # km/h
V_MAMODE_UNIT = "km/h"

# ------------------------------------------------------------
# V_MAXTRAIN (7.5.1.160)
# ------------------------------------------------------------
# Maximum train speed
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_MAXTRAIN_RANGE = (0, 120)
# Reserved coded values
# 121–127: Spare
V_MAXTRAIN_BITS = 7
V_MAXTRAIN_RESOLUTION = 5  # km/h
V_MAXTRAIN_UNIT = "km/h"

# ------------------------------------------------------------
# V_NVALLOWOVTRP (7.5.1.161)
# ------------------------------------------------------------
# Speed limit allowing the driver to select the "override" function
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_NVALLOWTRP_RANGE = (0, 127)
V_NVALLOWTRP_VALUES = {}
V_NVALLOWTRP_BITS = 7
V_NVALLOWTRP_RESOLUTION = 5  # km/h
V_NVALLOWTRP_UNIT = "km/h"
# Tutti gli altri valori 121..127 sono
# "Reserved for future use" e VALIDI secondo Subset
for v in range(0, 127):
        if v <= 120:
            V_NVALLOWTRP_VALUES[v] = {
                "label": f"{v * V_NVALLOWTRP_RESOLUTION} km/h",
                "valid": True,
            }
        else:
            V_NVALLOWTRP_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }


# ------------------------------------------------------------
# V_NVKVINT (7.5.1.161.1)
# ------------------------------------------------------------
# Speed step used to define the integrated correction factor Kv
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_NVKVINT_RANGE = (0, 127)
V_NVKVINT_VALUES = {}
V_NVKVINT_BITS = 7
V_NVKVINT_RESOLUTION = 5  # km/h
V_NVKVINT_UNIT = "km/h"
# Tutti gli altri valori 121..127 sono
# "Reserved for future use" e VALIDI secondo Subset
for v in range(0, 127):
        if v <= 120:
            V_NVKVINT_VALUES[v] = {
                "label": f"{v * V_NVKVINT_RESOLUTION} km/h",
                "valid": True,
            }
        else:
            V_NVKVINT_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }

# ------------------------------------------------------------
# V_NVLIMSUPERV (7.5.1.162)
# ------------------------------------------------------------
# Limited Supervision mode speed limit
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------

# Coded physical range
V_NVLIMSUPERV_RANGE = (0, 127)
V_NVLIMSUPERV_VALUES = {}
V_NVLIMSUPERV_BITS = 7
V_NVLIMSUPERV_RESOLUTION = 5  # km/h
V_NVLIMSUPERV_UNIT = "km/h"
# Tutti gli altri valori 121..127 sono
# "Reserved for future use" e VALIDI secondo Subset
for v in range(0, 127):
        if v <= 120:
            V_NVLIMSUPERV_VALUES[v] = {
                "label": f"{v * V_NVLIMSUPERV_RESOLUTION} km/h",
                "valid": True,
            }
        else:
            V_NVLIMSUPERV_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }
            
# ------------------------------------------------------------
# V_NVONSIGHT (7.5.1.162.1)
# ------------------------------------------------------------
# On Sight mode speed limit
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_NVONSIGHT_RANGE = (0, 120)
V_NVONSIGHT_VALUES = {}
V_NVONSIGHT_BITS = 7
V_NVONSIGHT_RESOLUTION = 5  # km/h
V_NVONSIGHT_UNIT = "km/h"
# Tutti gli altri valori 121..127 sono
# "Reserved for future use" e VALIDI secondo Subset
for v in range(0, 127):
        if v <= 120:
            V_NVONSIGHT_VALUES[v] = {
                "label": f"{v * V_NVONSIGHT_RESOLUTION} km/h",
                "valid": True,
            }
        else:
            V_NVONSIGHT_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }

# ------------------------------------------------------------
# V_NVSUPOVTRP (7.5.1.163)
# ------------------------------------------------------------
# Override speed limit to be supervised when the "override" function is active
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_NVSUPVTRP_RANGE = (0, 127)
V_NVSUPVTRP_VALUES = {}
V_NVSUPVTRP_BITS = 7
V_NVSUPVTRP_RESOLUTION = 5  # km/h
V_NVSUPVTRP_UNIT = "km/h"
# Tutti gli altri valori 121..127 sono
# "Reserved for future use" e VALIDI secondo Subset
for v in range(0, 127):
        if v <= 120:
            V_NVSUPVTRP_VALUES[v] = {
                "label": f"{v * V_NVSUPVTRP_RESOLUTION} km/h",
                "valid": True,
            }
        else:
            V_NVSUPVTRP_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }

# ------------------------------------------------------------
# V_NVREL (7.5.1.164)
# ------------------------------------------------------------
# Release speed
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------

# Coded physical range
V_NVREL_RANGE = (0, 120)
V_NVREL_VALUES = {}
V_NVREL_BITS = 7
V_NVREL_RESOLUTION = 5  # km/h
V_NVREL_UNIT = "km/h"
# Tutti gli altri valori 121..127 sono
# "Reserved for future use" e VALIDI secondo Subset
for v in range(0, 127):
        if v <= 120:
            V_NVREL_VALUES[v] = {
                "label": f"{v * V_NVREL_RESOLUTION} km/h",
                "valid": True,
            }
        else:
            V_NVREL_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }


# ------------------------------------------------------------
# V_NVSHUNT (7.5.1.165)
# ------------------------------------------------------------
# Shunting mode speed limit
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------

# Coded physical range
V_NVSHUNT_RANGE = (0, 120)
V_NVSHUNT_VALUES = {}
V_NVSHUNT_BITS = 7
V_NVSHUNT_RESOLUTION = 5  # km/h
V_NVSHUNT_UNIT = "km/h"

# Tutti gli altri valori 121..127 sono "Reserved for future use"
# e VALIDI secondo Subset-026
for v in range(0, 128):
    if v <= 120:
        V_NVSHUNT_VALUES[v] = {
            "label": f"{v * V_NVSHUNT_RESOLUTION} km/h",
            "valid": True,
        }
    else:
        V_NVSHUNT_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }

# ------------------------------------------------------------
# V_NVSTFF (7.5.1.166)
# ------------------------------------------------------------
# Staff Responsible mode speed limit
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_NVSTFF_RANGE = (0, 120)
V_NVSTFF_VALUES = {}
V_NVSTFF_BITS = 7
V_NVSTFF_RESOLUTION = 5  # km/h
V_NVSTFF_UNIT = "km/h"
# Tutti gli altri valori 121..127 sono "Reserved for future use"
# e VALIDI secondo Subset-026
for v in range(0, 128):
    if v <= 120:
        V_NVSTFF_VALUES[v] = {
            "label": f"{v * V_NVSTFF_RESOLUTION} km/h",
            "valid": True,
        }
    else:
        V_NVSTFF_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }

# ------------------------------------------------------------
# V_NVUNFIT (7.5.1.167)
# ------------------------------------------------------------
# Unfitted mode speed limit
# This variable is part of the National Values.
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_NVUNFIT_RANGE = (0, 120)
V_NVUNFIT_VALUES = {}
V_NVUNFIT_BITS = 7
V_NVUNFIT_RESOLUTION = 5  # km/h
V_NVUNFIT_UNIT = "km/h"
# Tutti gli altri valori 121..127 sono "Reserved for future use"
# e VALIDI secondo Subset-026
for v in range(0, 128):
    if v <= 120:
        V_NVUNFIT_VALUES[v] = {
            "label": f"{v * V_NVUNFIT_RESOLUTION} km/h",
            "valid": True,
        }
    else:
        V_NVUNFIT_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }

# ------------------------------------------------------------
# V_RELEASEDP (7.5.1.168)
# ------------------------------------------------------------
# Release speed associated with the danger point
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------

# Coded physical range
V_RELEASEDP_RANGE = (0, 125)
V_RELEASEDP_VALUES = {}
V_RELEASEDP_BITS = 7
V_RELEASEDP_RESOLUTION = 5  # km/h
V_RELEASEDP_UNIT = "km/h"

for v in range(0, 128):
    if v <= 125:
        V_RELEASEDP_VALUES[v] = {
            "label": f"{v * V_RELEASEDP_RESOLUTION} km/h",
            "valid": True,
        }
    elif v == 126:
        V_RELEASEDP_VALUES[v] = {
            "label": "Use onboard calculated release speed",
            "valid": True,
        }
    elif v == 127:
        V_RELEASEDP_VALUES[v] = {
            "label": "Use national value",
            "valid": True,
        }

# ------------------------------------------------------------
# V_RELEASEOL (7.5.1.169)
# ------------------------------------------------------------
# Release speed associated with the overlap
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_RELEASEOL_RANGE = (0, 125)
V_RELEASEOL_VALUES = {}
V_RELEASEOL_BITS = 7
V_RELEASEOL_RESOLUTION = 5  # km/h
V_RELEASEOL_UNIT = "km/h"
for v in range(0, 128):
    if v <= 125:
        V_RELEASEOL_VALUES[v] = {
            "label": f"{v * V_RELEASEOL_RESOLUTION} km/h",
            "valid": True,
        }
    elif v == 126:
        V_RELEASEOL_VALUES[v] = {
            "label": "Use onboard calculated release speed",
            "valid": True,
        }
    elif v == 127:
        V_RELEASEOL_VALUES[v] = {
            "label": "Use national value",
            "valid": True,
        }

# ------------------------------------------------------------
# V_REVERSE (7.5.1.170)
# ------------------------------------------------------------
# Reversing mode speed limit
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_REVERSE_RANGE = (0, 120)
V_REVERSE_VALUES = {}
V_REVERSE_BITS = 7
V_REVERSE_RESOLUTION = 5  # km/h
V_REVERSE_UNIT = "km/h"
# Tutti gli altri valori 121..127 sono "Reserved for future use"
# e VALIDI secondo Subset-026
for v in range(0, 128):
    if v <= 120:
        V_REVERSE_VALUES[v] = {
            "label": f"{v * V_REVERSE_RESOLUTION} km/h",
            "valid": True,
        }
    else:
        V_REVERSE_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }

# ------------------------------------------------------------
# V_STATIC (7.5.1.171)
# ------------------------------------------------------------
# Basic static speed profile
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------

# Coded physical range
V_STATIC_RANGE = (0, 120)
V_STATIC_VALUES = {}
V_STATIC_BITS = 7
V_STATIC_RESOLUTION = 5  # km/h
V_STATIC_UNIT = "km/h"

for v in range(0, 128):
    if v <= 120:
        V_STATIC_VALUES[v] = {
            "label": f"{v * V_STATIC_RESOLUTION} km/h",
            "valid": True,
        }
    elif 121 <= v <= 126:
        V_STATIC_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }
    elif v == 127:
        V_STATIC_VALUES[v] = {
            "label": "Non-numerical value: static speed profile description ends at D_STATIC(n)",
            "valid": True,
        }

# ------------------------------------------------------------
# V_TRAIN (7.5.1.172)
# ------------------------------------------------------------
# Train speed
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------
# Coded physical range
V_TRAIN_RANGE = (0, 120)
V_TRAIN_VALUES = {}
V_TRAIN_BITS = 7
V_TRAIN_RESOLUTION = 5  # km/h
V_TRAIN_UNIT = "km/h"
# Valori 121..127 riservati (validi secondo Subset-026)
for v in range(0, 128):
    if v <= 120:
        V_TRAIN_VALUES[v] = {
            "label": f"{v * V_TRAIN_RESOLUTION} km/h",
            "valid": True,
        }
    else:
        V_TRAIN_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }

# ------------------------------------------------------------
# V_TSR (7.5.1.173)
# ------------------------------------------------------------
# Permitted speed for the temporary speed restriction
# Length: 7 bits
# Resolution: 5 km/h
# ------------------------------------------------------------

# Coded physical range
V_TSR_RANGE = (0, 120)
V_TSR_VALUES = {}
V_TSR_BITS = 7
V_TSR_RESOLUTION = 5  # km/h
V_TSR_UNIT = "km/h"
# Valori 121..127 riservati (validi secondo Subset-026)
for v in range(0, 128):
    if v <= 120:
        V_TSR_VALUES[v] = {
            "label": f"{v * V_TSR_RESOLUTION} km/h",
            "valid": True,
        }
    else:
        V_TSR_VALUES[v] = {
            "label": "Reserved for future use",
            "valid": True,
        }

# ------------------------------------------------------------
# X_TEXT (7.5.1.174)
# ------------------------------------------------------------
# Text String Element
# Each element contains one character coded as ISO 8859-1 (Latin-1)
# Length: 8 bits
# ------------------------------------------------------------

X_TEXT_RANGE = (0, 255)
X_TEXT_VALUES = {}
X_TEXT_BITS = 8
X_TEXT_UNIT = "character (ISO 8859-1)"

for v in range(0, 256):
    try:
        char = chr(v)  # ISO 8859-1: 0..255 valid
        X_TEXT_VALUES[v] = {
            "label": f"'{char}'",
            "valid": True,
        }
    except ValueError:
        # Caso puramente difensivo (in pratica non si verifica)
        X_TEXT_VALUES[v] = {
            "label": "Invalid character",
            "valid": False,
        }



