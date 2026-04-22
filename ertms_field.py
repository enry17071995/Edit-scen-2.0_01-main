# ertms_fields.py
from dataclasses import dataclass
from typing import Optional, Dict
from unicodedata import name
import ertms_value

@dataclass
class ERTMSField:
    name: str
    bits: int
    values: Optional[Dict[int, str]] = None
    min_value: Optional[int] = None
    max_value: Optional[int] = None
    special_values: Optional[Dict[int, str]] = None
    description: str = ""
    category: str = "general"
    flag = False

A_NVMAXREDADH1 = ERTMSField(name="A_NVMAXREDADH1",bits=ertms_value.A_NVMAXREDADH1_BITS,min_value=0,max_value=63,
    description="Maximum deceleration under reduced adhesion conditions",category="national_value",)

A_NVMAXREDADH2 = ERTMSField(name="A_NVMAXREDADH2",bits=ertms_value.A_NVMAXREDADH2_BITS,min_value=0,max_value=63,
    description="Maximum deceleration under reduced adhesion conditions (2)",category="national_value",)

A_NVMAXREDADH3 = ERTMSField(name="A_NVMAXREDADH3",bits=ertms_value.A_NVMAXREDADH3_BITS,min_value=0,max_value=63,
    description="Maximum deceleration under reduced adhesion conditions (3)",category="national_value",)

A_NVP12 = ERTMSField(name="A_NVP12",bits=ertms_value.A_NVP12_BITS,min_value=0,max_value=63,
    description="Lower deceleration limit to determine the set of Kv for Conventional Passenger trains",category="national_value",)

A_NVP23 = ERTMSField(name="A_NVP23",bits=ertms_value.A_NVP23_BITS,min_value=0,max_value=63,
    description="Upper deceleration limit to determine the set of Kv for Conventional Passenger trains",category="national_value",)

D_ADHESION = ERTMSField(name="D_ADHESION",bits=ertms_value.D_ADHESION_BITS,min_value=ertms_value.D_ADHESION_RANGE[0],max_value=ertms_value.D_ADHESION_RANGE[1],
    description="Distance to start of area with reduced adhesion factor",category="packet",)

D_AXLELOAD = ERTMSField(name="D_AXLELOAD",bits=ertms_value.D_AXLELOAD_BITS,min_value=ertms_value.D_AXLELOAD_RANGE[0],max_value=ertms_value.D_AXLELOAD_RANGE[1],
    description="Incremental distance to the start of the next axle load speed profile",category="packet",)

D_CURRENT = ERTMSField(name="D_CURRENT",bits=ertms_value.D_CURRENT_BITS,min_value=ertms_value.D_CURRENT_RANGE[0],
    max_value=ertms_value.D_CURRENT_RANGE[1],description="Distance to change of allowed current consumption",category="packet",)

D_CYCLOC = ERTMSField(name="D_CYCLOC",bits=ertms_value.D_CYCLOC_BITS,min_value=ertms_value.D_CYCLOC_RANGE[0],max_value=ertms_value.D_CYCLOC_RANGE[1],
    description="Distance between two position reports from the train",category="packet",)

D_DP = ERTMSField(name="D_DP",bits=ertms_value.D_DP_BITS,min_value=ertms_value.D_DP_RANGE[0],max_value=ertms_value.D_DP_RANGE[1],
    description="Distance from the End of Movement Authority to danger point",category="packet",)

D_EMERGENCYSTOP = ERTMSField(name="D_EMERGENCYSTOP",bits=ertms_value.D_EMERGENCYSTOP_BITS,min_value=ertms_value.D_EMERGENCYSTOP_RANGE[0],
    max_value=ertms_value.D_EMERGENCYSTOP_RANGE[1],description="Distance to emergency stop location",category="packet",)

D_ENDTIMERSTARTLOC = ERTMSField(
    name="D_ENDTIMERSTARTLOC",bits=ertms_value.D_ENDTIMERSTARTLOC_BITS,min_value=ertms_value.D_ENDTIMERSTARTLOC_RANGE[0],
    max_value=ertms_value.D_ENDTIMERSTARTLOC_RANGE[1],description="Distance from End section timer start location to the End of Movement Authority",
    category="packet",)

D_GRADIENT = ERTMSField(name="D_GRADIENT",bits=ertms_value.D_GRADIENT_BITS,min_value=ertms_value.D_GRADIENT_RANGE[0],
    max_value=ertms_value.D_GRADIENT_RANGE[1],description="Incremental distance to next change of gradient",category="packet",)

D_INFILL = ERTMSField(name="D_INFILL",bits=ertms_value.D_INFILL_BITS,min_value=ertms_value.D_INFILL_RANGE[0],max_value=ertms_value.D_INFILL_RANGE[1],
    description="Distance to location where to connect/disconnect to a radio infill unit",category="packet",)

D_LEVELTR = ERTMSField(name="D_LEVELTR",bits=ertms_value.D_LEVELTR_BITS,min_value=ertms_value.D_LEVELTR_RANGE[0],
    max_value=ertms_value.D_LEVELTR_RANGE[1],description="Distance to level transition",category="packet",)

D_LINK = ERTMSField(name="D_LINK",bits=ertms_value.D_LINK_BITS,min_value=ertms_value.D_LINK_RANGE[0],max_value=ertms_value.D_LINK_RANGE[1],
    description="Incremental linking distance to next linked balise group",category="packet",)

D_LOC = ERTMSField(name="D_LOC",bits=ertms_value.D_LOC_BITS,min_value=ertms_value.D_LOC_RANGE[0],max_value=ertms_value.D_LOC_RANGE[1],
    description="Incremental distance between locations where the train has to report its position.",category="packet",)

D_LOOP = ERTMSField(name="D_LOOP",bits=ertms_value.D_LOOP_BITS,min_value=ertms_value.D_LOOP_RANGE[0],max_value=ertms_value.D_LOOP_RANGE[1],
    description="Distance between EOLM and start of loop",category="packet",)

D_LRBG = ERTMSField(name="D_LRBG",bits=ertms_value.D_LRBG_BITS,min_value=ertms_value.D_LRBG_RANGE[0],max_value=ertms_value.D_LRBG_RANGE[1],
    description="Distance between the last relevant balise group and the estimated front end of the train",category="packet",)

D_LX = ERTMSField(name="D_LX",bits=ertms_value.D_LX_BITS,min_value=ertms_value.D_LX_RANGE[0],max_value=ertms_value.D_LX_RANGE[1],
    description="Distance to LX start location",category="packet",)

D_MAMODE = ERTMSField(name="D_MAMODE",bits=ertms_value.D_MAMODE_BITS,min_value=ertms_value.D_MAMODE_RANGE[0],
    max_value=ertms_value.D_MAMODE_RANGE[1],description="Incremental distance to the start of the next Mode Profile",category="packet",)

D_NOVTRP = ERTMSField(name="D_NOVTRP",bits=ertms_value.D_NOVTRP_BITS,min_value=ertms_value.D_NOVTRP_RANGE[0],
    max_value=ertms_value.D_NOVTRP_RANGE[1], description="Maximum distance for overriding the train trip",category="national_value",)

D_NVOVTRP  = ERTMSField(name="D_NVOVTRP",bits=ertms_value.D_NVOTRP_BITS,min_value=ertms_value.D_NVOTRP_RANGE[0],max_value=ertms_value.D_NVOTRP_RANGE[1],
    description="Maximum distance for reversing in Post Trip mode",category="national_value",)

D_NVROLL = ERTMSField(name="D_NVROLL",bits=ertms_value.D_NVROLL_BITS,min_value=ertms_value.D_NVROLL_RANGE[0],
    max_value=ertms_value.D_NVROLL_RANGE[1],description="Roll away distance limit",category="national_value",)

Q_NVSBTSPERM = ERTMSField(name="Q_NVSBTSPERM",bits=ertms_value.Q_NVSBTSPERM_BITS, values= ertms_value.Q_NVSBTSPERM_VALUES,
                          description="Permission to use service brake in target speed monitoring ",category="national_value",)

Q_NVGUIPERM = ERTMSField(name="Q_NVGUIPERM", bits=ertms_value.Q_NVGUPERM_BITS, values= ertms_value.Q_NVGUPERM_VALUES,
                          description="Permission to use the guidance curve",category="national_value",)

Q_NVSBFBPERM = ERTMSField(name="Q_NVGUIPERM", bits=ertms_value.Q_NVGUPERM_BITS, values= ertms_value.Q_NVGUPERM_VALUES,
                          description="Permission to use the guidance curve",category="national_value",)

D_NVSTFF = ERTMSField(name="D_NVSTFF",bits=ertms_value.D_NVSTFF_BITS,min_value=ertms_value.D_NVSTFF_RANGE[0],
    max_value=ertms_value.D_NVSTFF_RANGE[1],description="Maximum distance for running in Staff Responsible mode",category="national_value",)

D_OL = ERTMSField(name="D_OL",bits=ertms_value.D_OL_BITS,min_value=ertms_value.D_OL_RANGE[0],max_value=ertms_value.D_OL_RANGE[1],
    description="Distance from the End of Movement Authority to the end of overlap",category="packet",)

D_PBD = ERTMSField(name="D_PBD",bits=ertms_value.D_PBD_BITS,min_value=ertms_value.D_PBD_RANGE[0],max_value=ertms_value.D_PBD_RANGE[1],
    description="Permitted Braking Distance",category="packet",)

D_PBDSR = ERTMSField(name="D_PBDSR",bits=ertms_value.D_PBDSR_BITS,min_value=ertms_value.D_PBDSR_RANGE[0],max_value=ertms_value.D_PBDSR_RANGE[1],
    description="Incremental distance to the start of the next speed restriction to ensure permitted braking distance",category="packet",)

D_POSOFF = ERTMSField(name="D_POSOFF",bits=ertms_value.D_POSOFF_BITS,min_value=ertms_value.D_POSOFF_RANGE[0],max_value=ertms_value.D_POSOFF_RANGE[1],
    description="Offset from the geographical position reference balise group to the track kilometre reference",category="packet",)

D_RBCTR = ERTMSField(name="D_RBCTR",bits=ertms_value.D_RBCTR_BITS,min_value=ertms_value.D_RBCTR_RANGE[0],max_value=ertms_value.D_RBCTR_RANGE[1],
    description="Distance to RBC transition",category="packet",)

D_REF = ERTMSField(name="D_REF",bits=ertms_value.D_REF_BITS,min_value=ertms_value.D_REF_RANGE[0],max_value=ertms_value.D_REF_RANGE[1],
    description="Reference distance between LRBG and the shifted location reference",category="packet",)

D_REVERSE = ERTMSField(name="D_REVERSE",bits=ertms_value.D_REVERSE_BITS,min_value=ertms_value.D_REVERSE_RANGE[0],
    max_value=ertms_value.D_REVERSE_RANGE[1],description="Maximum distance to run in Reverse (RV) mode",category="packet",)

D_SECTIONTIMERSTOPLOC = ERTMSField(name="D_SECTIONTIMERSTOPLOC",bits=ertms_value.D_SECTIONTIMERSTOPLOC_BITS,
    min_value=ertms_value.D_SECTIONTIMERSTOPLOC_RANGE[0],max_value=ertms_value.D_SECTIONTIMERSTOPLOC_RANGE[1],
    description="Distance from the beginning of the section to the Section Timeout stop location",category="packet",)

D_SR = ERTMSField(name="D_SR",bits=ertms_value.D_SR_BITS,min_value=ertms_value.D_SR_RANGE[0],
    max_value=ertms_value.D_SR_RANGE[1],description="Distance that can be run in Staff Responsible (SR) mode",category="packet",)

D_STARTOL = ERTMSField(name="D_STARTOL",bits=ertms_value.D_STARTOL_BITS,min_value=ertms_value.D_STARTOL_RANGE[0],
    max_value=ertms_value.D_STARTOL_RANGE[1],description="Distance from overlap timer start location to the End of Movement Authority",category="packet",)

D_STARTREVERSE = ERTMSField(name="D_STARTREVERSE",bits=ertms_value.D_STARTREVERSE_BITS,min_value=ertms_value.D_STARTREVERSE_RANGE[0],
    max_value=ertms_value.D_STARTREVERSE_RANGE[1],description="Distance to start of reversing permitted area",category="packet",)

D_STATIC = ERTMSField(name="D_STATIC",bits=ertms_value.D_STATIC_BITS,min_value=ertms_value.D_STATIC_RANGE[0],
    max_value=ertms_value.D_STATIC_RANGE[1],description="Incremental distance to next discontinuity in an international SSP profile",category="packet",)

D_SUITABILITY = ERTMSField(name="D_SUITABILITY",bits=ertms_value.D_SUITABILITY_BITS,min_value=ertms_value.D_SUITABILITY_RANGE[0],
    max_value=ertms_value.D_SUITABILITY_RANGE[1],description="Distance to change in route suitability",category="packet",)

D_TAFDISPLAY = ERTMSField(name="D_TAFDISPLAY",bits=ertms_value.D_TAFDISPLAY_BITS,min_value=ertms_value.D_TAFDISPLAY_RANGE[0],
    max_value=ertms_value.D_TAFDISPLAY_RANGE[1],description="Distance from where a track ahead free request shall be displayed",category="packet",)

D_TEXTDISPLAY = ERTMSField(name="D_TEXTDISPLAY",bits=ertms_value.D_TEXTDISPLAY_BITS,min_value=ertms_value.D_TEXTDISPLAY_RANGE[0],
    max_value=ertms_value.D_TEXTDISPLAY_RANGE[1],description="Distance from where a text shall be displayed",category="packet",)

D_TRACKINIT = ERTMSField(name="D_TRACKINIT",bits=ertms_value.D_TRACKINIT_BITS,min_value=ertms_value.D_TRACKINIT_RANGE[0],
    max_value=ertms_value.D_TRACKINIT_RANGE[1],description="Distance to start of empty profile or to resume track description",category="packet",)

D_TRACKCOND = ERTMSField(name="D_TRACKCOND",bits=ertms_value.D_TRACKCOND_BITS,min_value=ertms_value.D_TRACKCOND_RANGE[0],
    max_value=ertms_value.D_TRACKCOND_RANGE[1],description="Incremental distance to where track conditions change",category="packet",)

D_TRACTION = ERTMSField(name="D_TRACTION",bits=ertms_value.D_TRACTION_BITS,min_value=ertms_value.D_TRACTION_RANGE[0],
    max_value=ertms_value.D_TRACTION_RANGE[1],description="Distance to change of traction",category="packet",)

D_TSR = ERTMSField(name="D_TSR",bits=ertms_value.D_TSR_BITS,min_value=ertms_value.D_TSR_RANGE[0],
    max_value=ertms_value.D_TSR_RANGE[1],description="Distance to beginning of temporary speed restriction",category="packet",)

D_VALIDNV = ERTMSField(name="D_VALIDNV",bits=ertms_value.D_VALIDNV_BITS,min_value=ertms_value.D_VALIDNV_RANGE[0],
    max_value=ertms_value.D_VALIDNV_RANGE[1],description="Distance to start of validity of national values",category="packet",)

G_A = ERTMSField(name="G_A",bits=ertms_value.G_A_BITS,min_value=ertms_value.G_A_RANGE[0],
    max_value=ertms_value.G_A_RANGE[1],description="Absolute value of the engineered gradient",category="packet",)

G_PBDSR = ERTMSField(name="G_PBDSR",bits=ertms_value.G_PBDSR_BITS,min_value=ertms_value.G_PBDSR_RANGE[0],
    max_value=ertms_value.G_PBDSR_RANGE[1],description="Gradient to ensure permitted braking distance",category="packet",) 

G_TSR = ERTMSField(name="G_TSR",bits=ertms_value.G_TSR_BITS,min_value=ertms_value.G_TSR_RANGE[0],
    max_value=ertms_value.G_TSR_RANGE[1],description="Default gradient for TSR supervision",category="packet",)

L_ACKLEVELTR = ERTMSField(name="L_ACKLEVELTR",bits=ertms_value.L_ACKLEVELTR_BITS,min_value=ertms_value.L_ACKLEVELTR_RANGE[0],
    max_value=ertms_value.L_ACKLEVELTR_RANGE[1],description="Length of the acknowledgement area in rear of the required level",category="packet",)

L_ACKMAMODE = ERTMSField(name="L_ACKMAMODE",bits=ertms_value.L_ACKMAMODE_BITS,min_value=ertms_value.L_ACKMAMODE_RANGE[0],
    max_value=ertms_value.L_ACKMAMODE_RANGE[1],description="Length of the acknowledgement area in rear of the start of the required mode",category="packet",)

L_ADHESION = ERTMSField(name="L_ADHESION",bits=ertms_value.L_ADHESION_BITS,min_value=ertms_value.L_ADHESION_RANGE[0],
    max_value=ertms_value.L_ADHESION_RANGE[1],description="Length of reduced adhesion",category="packet",)

L_AXLELOAD = ERTMSField(name="L_AXLELOAD",bits=ertms_value.L_AXLELOAD_BITS,min_value=ertms_value.L_AXLELOAD_RANGE[0],
    max_value=ertms_value.L_AXLELOAD_RANGE[1],description="Length of speed restriction due to axle load",category="packet",)

L_DOUBTOVER = ERTMSField(name="L_DOUBTOVER",bits=ertms_value.L_DOUBTOVER_BITS,min_value=ertms_value.L_DOUBTOVER_RANGE[0],
    max_value=ertms_value.L_DOUBTOVER_RANGE[1],description="Over-reading amount plus the Q_LOCACC of the LRBG",category="packet",)

L_DOUBTUNDER = ERTMSField(name="L_DOUBTUNDER",bits=ertms_value.L_DOUBTUNDER_BITS,min_value=ertms_value.L_DOUBTUNDER_RANGE[0],
    max_value=ertms_value.L_DOUBTUNDER_RANGE[1],description="Under-reading amount plus the Q_LOCACC of the LRBG",category="packet",)

L_ENDSECTION = ERTMSField(name="L_ENDSECTION",bits=ertms_value.L_ENDSECTION_BITS,min_value=ertms_value.L_ENDSECTION_RANGE[0],
    max_value=ertms_value.L_ENDSECTION_RANGE[1],description="Length of the End section in the Movement Authority",category="packet",)

L_LOOP = ERTMSField(name="L_LOOP",bits=ertms_value.L_LOOP_BITS,min_value=ertms_value.L_LOOP_RANGE[0],
    max_value=ertms_value.L_LOOP_RANGE[1],description="Length of loop starting from the distance indicated by D_LOOP",category="packet",)

L_LX = ERTMSField(name="L_LX",bits=ertms_value.L_LX_BITS,min_value=ertms_value.L_LX_RANGE[0],max_value=ertms_value.L_LX_RANGE[1],
    description="Length of the LX area",category="packet",)

L_MAMODE = ERTMSField(name="L_MAMODE",bits=ertms_value.L_MAMODE_BITS,min_value=ertms_value.L_MAMODE_RANGE[0],
    max_value=ertms_value.L_MAMODE_RANGE[1],description="Length of the area of the required mode",category="packet",)

L_MESSAGE = ERTMSField(name="L_MESSAGE",bits=ertms_value.L_MESSAGE_BITS,min_value=ertms_value.L_MESSAGE_RANGE[0],
    max_value=ertms_value.L_MESSAGE_RANGE[1],description="Message length in bytes including header and all packets",category="header",)

L_NVKRINT = ERTMSField(name="L_NVKRINT",bits=ertms_value.L_NVKRINT_BITS,min_value=ertms_value.L_NVKRINT_RANGE[0],
    max_value=ertms_value.L_NVKRINT_RANGE[1],description="Train length step used to define the integrated correction factor Kr",category="national_value",)

L_PACKET = ERTMSField(name="L_PACKET",bits=ertms_value.L_PACKET_BITS,min_value=ertms_value.L_PACKET_RANGE[0],
    max_value=ertms_value.L_PACKET_RANGE[1],description="Packet length in bits including packet header",category="packet_header",)

L_PBDSR = ERTMSField(name="L_PBDSR",bits=ertms_value.L_PBDSR_BITS,min_value=ertms_value.L_PBDSR_RANGE[0],
    max_value=ertms_value.L_PBDSR_RANGE[1],description="Length of speed restriction to ensure permitted braking distance",category="packet",)

L_REVERSEAREA = ERTMSField(name="L_REVERSEAREA",bits=ertms_value.L_REVERSEAREA_BITS,min_value=ertms_value.L_REVERSEAREA_RANGE[0],
    max_value=ertms_value.L_REVERSEAREA_RANGE[1],description="Length of the reversing permitted area",category="packet",)

L_SECTION = ERTMSField(name="L_SECTION",bits=ertms_value.L_SECTION_BITS,min_value=ertms_value.L_SECTION_RANGE[0],
    max_value=ertms_value.L_SECTION_RANGE[1],description="Length of section in the Movement Authority",category="packet",)

L_STOPLX = ERTMSField(name="L_STOPLX",bits=ertms_value.L_STOPLX_BITS,min_value=ertms_value.L_STOPLX_RANGE[0],
    max_value=ertms_value.L_STOPLX_RANGE[1],description="Length of the stopping area in rear of the start of the LX area",category="packet",)

L_TAFDISPLAY = ERTMSField(name="L_TAFDISPLAY",bits=ertms_value.L_TAFDISPLAY_BITS,min_value=ertms_value.L_TAFDISPLAY_RANGE[0],
    max_value=ertms_value.L_TAFDISPLAY_RANGE[1],description="Length on which a track ahead free request shall be displayed",category="packet",)

L_TEXT = ERTMSField(name="L_TEXT",bits=ertms_value.L_TEXT_BITS,min_value=ertms_value.L_TEXT_RANGE[0],
    max_value=ertms_value.L_TEXT_RANGE[1],description="Length of text string in number of text elements",category="packet",)

L_TEXTDISPLAY = ERTMSField(name="L_TEXTDISPLAY",bits=ertms_value.L_TEXTDISPLAY_BITS,min_value=ertms_value.L_TEXTDISPLAY_RANGE[0],
    max_value=ertms_value.L_TEXTDISPLAY_RANGE[1], description="Length on which a text shall be displayed",category="packet",)

L_TRACKCOND = ERTMSField(name="L_TRACKCOND",bits=ertms_value.L_TRACKCOND_BITS,min_value=ertms_value.L_TRACKCOND_RANGE[0],
    max_value=ertms_value.L_TRACKCOND_RANGE[1],description="Length for which the defined track condition is valid",category="packet",)

L_TRAIN = ERTMSField(name="L_TRAIN",bits=ertms_value.L_TRAIN_BITS,min_value=ertms_value.L_TRAIN_RANGE[0],
    max_value=ertms_value.L_TRAIN_RANGE[1],description="Absolute real train length",category="packet",)

L_TRAININT = ERTMSField(name="L_TRAININT",bits=ertms_value.L_TRAININT_BITS,min_value=ertms_value.L_TRAININT_RANGE[0],
    max_value=ertms_value.L_TRAININT_RANGE[1],description="Safe train length",category="packet",)

L_TSR = ERTMSField(name="L_TSR",bits=ertms_value.L_TSR_BITS,min_value=ertms_value.L_TSR_RANGE[0],
    max_value=ertms_value.L_TSR_RANGE[1],description="Length of the temporary speed restriction",category="packet",)

M_ACK = ERTMSField(name="M_ACK",bits=ertms_value.M_ACK_BITS,values=ertms_value.M_ACK_VALUES,
    description="Acknowledgement of level transition",category="packet",) 

M_ADHESION = ERTMSField(name="M_ADHESION",bits=ertms_value.M_ADHESION_BITS,values=ertms_value.M_ADHESION_VALUES,
    description="Adhesion factor",category="packet",)

M_AIRTIGHT = ERTMSField(name="M_AIRTIGHT",bits=ertms_value.M_AIRTIGHT_BITS,values=ertms_value.M_AIRTIGHT_VALUES,
    description="Indicates whether the train is fitted with an airtight system",category="packet",)

M_AXLELOADCAT = ERTMSField(name="M_AXLELOADCAT",bits=ertms_value.M_AXLELOADCAT_BITS,
    values=ertms_value.M_AXLELOADCAT_VALUES,description="Axle load category",category="packet",)

M_CURRENT = ERTMSField(name="M_CURRENT",bits=ertms_value.M_CURRENT_BITS,min_value=ertms_value.M_CURRENT_RANGE[0],
    max_value=ertms_value.M_CURRENT_RANGE[1],description="Allowed current consumption",category="packet",)

M_DUP = ERTMSField(name="M_DUP",bits=ertms_value.M_DUP_BITS,
                   values=ertms_value.M_DUP_VALUES,description="Duplicate balise qualifier",category="packet",)

M_ERROR = ERTMSField(name="M_ERROR",bits=ertms_value.M_ERROR_BITS,
    values=ertms_value.M_ERROR_VALUES,description="Identifier of the type of error",category="packet",)

M_LEVEL = ERTMSField(name="M_LEVEL",bits=ertms_value.M_LEVEL_BITS,
    values=ertms_value.M_LEVEL_VALUES,description="Current operating level",category="packet",)

M_LEVELTEXTDISPLAY = ERTMSField(name="M_LEVELTEXTDISPLAY",bits=ertms_value.M_LEVELTEXTDISPLAY_BITS,
    values=ertms_value.M_LEVELTEXTDISPLAY_VALUES,description="Onboard operating level for text display",category="packet",)

M_LEVELTR = ERTMSField(name="M_LEVELTR",bits=ertms_value.M_LEVELTR_BITS,
    values=ertms_value.M_LEVELTR_VALUES,description="Required operating level",category="packet",)

M_LINEGAUGE = ERTMSField(name="M_LINEGAUGE",
    bits=ertms_value.M_LINEGAUGE_BITS,description="Line gauge bitset defining permitted loading gauges on the line",category="packet",)

M_LOADINGGAUGE = ERTMSField(name="M_LOADINGGAUGE",bits=ertms_value.M_LOADINGGAUGE_BITS,
    values=ertms_value.M_LOADINGGAUGE_VALUES,description="Loading gauge profile of the train",category="packet",)

M_LOC = ERTMSField(name="M_LOC",bits=ertms_value.M_LOC_BITS,
    values=ertms_value.M_LOC_VALUES,description="Special location/moment where the train has to report its position",category="packet",)

M_MAMODE = ERTMSField(name="M_MAMODE",bits=ertms_value.M_MAMODE_BITS,
    values=ertms_value.M_MAMODE_VALUES,description="Required mode for a part of the Movement Authority",category="packet",)

M_MCOUNT = ERTMSField(name="M_MCOUNT",bits=ertms_value.M_MCOUNT_BITS,min_value=ertms_value.M_MCOUNT_RANGE[0],
    max_value=ertms_value.M_MCOUNT_RANGE[1],special_values=ertms_value.M_MCOUNT_SPECIAL_VALUES,description="Message counter identifying balise group telegram",category="header",)

M_MODE = ERTMSField(name="M_MODE",bits=ertms_value.M_MODE_BITS,
    values=ertms_value.M_MODE_VALUES,description="Onboard operating mode",category="packet",)

M_MODETEXTDISPLAY = ERTMSField(name="M_MODETEXTDISPLAY",bits=ertms_value.M_MODETEXTDISPLAY_BITS,
    values=ertms_value.M_MODETEXTDISPLAY_VALUES,description="Onboard operating mode for text display",category="packet",)

M_NVAVADH = ERTMSField(name="M_NVAVADH",bits=ertms_value.M_NVAVDH_BITS,min_value=ertms_value.M_NVAVDH_RANGE[0],
    max_value=ertms_value.M_NVAVDH_RANGE[1],description="Weighting factor for available wheel/rail adhesion",category="national_value",)

M_NVCONTACT = ERTMSField(name="M_NVCONTACT",bits=ertms_value.M_NVCONTACT_BITS,
    values=ertms_value.M_NVCONTACT_VALUES,description="Reaction to be performed when T_NVCONTACT timer elapses",category="national_value",)

M_NVDERUN = ERTMSField(name="M_NVDERUN",bits=ertms_value.M_NVDERUN_BITS,
    values=ertms_value.M_NVDERUN_VALUES,description="Entry of Driver ID permitted while running",category="national_value",)

M_NVEBCL = ERTMSField(name="M_NVEBCL",bits=ertms_value.M_NVEBCL_BITS,
    values=ertms_value.M_NVEBCL_VALUES,description="Confidence level for emergency brake safe deceleration on dry rails",category="national_value",)

M_NVKRINT = ERTMSField(name="M_NVKRINT",bits=ertms_value.M_NVKRINT_BITS,min_value=ertms_value.M_NVKRINT_RANGE[0],
    max_value=ertms_value.M_NVKRINT_RANGE[1],description="Integrated correction factor Kr (train length dependent)",category="national_value",)

M_NVKTINT = ERTMSField(name="M_NVKTINT",bits=ertms_value.M_NVKTINT_BITS,min_value=ertms_value.M_NVKTINT_RANGE[0],
    max_value=ertms_value.M_NVKTINT_RANGE[1],description="Integrated correction factor Kt",category="national_value",)

M_NVKVINT = ERTMSField(name="M_NVKVINT",bits=ertms_value.M_NVKVINT_BITS,min_value=ertms_value.M_NVKVINT_RANGE[0],
    max_value=ertms_value.M_NVKVINT_RANGE[1],description="Integrated correction factor Kv (speed dependent)",category="national_value",)

M_PLATFORM = ERTMSField(name="M_PLATFORM",bits=ertms_value.M_PLATFORM_BITS,
    values=ertms_value.M_PLATFORM_VALUES,description="Nominal height of platform above rail level",category="packet",)

M_POSITION = ERTMSField(name="M_POSITION",bits=ertms_value.M_POSITION_BITS,min_value=ertms_value.M_POSITION_RANGE[0],
    max_value=ertms_value.M_POSITION_RANGE[1],description="Track kilometre reference value used for geographical position reporting",category="packet",)

M_TRACKCOND = ERTMSField(name="M_TRACKCOND",bits=ertms_value.M_TRACKCOND_BITS,
    values=ertms_value.M_TRACKCOND_VALUES,description="Type of track condition",category="packet",)

M_VOLTAGE = ERTMSField(name="M_VOLTAGE",bits=ertms_value.M_VOLTAGE_BITS,
    values=ertms_value.M_VOLTAGE_VALUES,description="Traction system voltage",category="packet",)

M_VERSION = ERTMSField(name="M_VERSION",bits=  ertms_value.M_VERSION_BITS,
    values={k: v["label"] for k, v in ertms_value.M_VERSION_VALUES.items()},description="ETCS system version",category="header",)

N_AXLE = ERTMSField(name="N_AXLE",bits=ertms_value.N_AXLE_BITS,min_value=ertms_value.N_AXLE_RANGE[0],
    max_value=ertms_value.N_AXLE_RANGE[1],description="Number of axles of the engine",category="packet",)

N_ITER = ERTMSField(name="N_ITER",bits=ertms_value.N_ITER_BITS,min_value=ertms_value.N_ITER_RANGE[0],
    max_value=ertms_value.N_ITER_RANGE[1],description="Number of iterations of a repeating group of variables",category="packet",)

N_PIG = ERTMSField(name="N_PIG",bits=ertms_value.N_PIG_BITS,values=ertms_value.N_PIG_VALUES,
        description="Position in balise group",category="header",)

N_TOTAL = ERTMSField(name="N_TOTAL",bits=ertms_value.N_TOTAL_BITS,values=ertms_value.N_TOTAL_VALUES,
    description="Total balises in group",)

NC_CDDIFF = ERTMSField(name="NC_CDDIFF",bits=ertms_value.NC_CDDIFF_BITS,
    values=ertms_value.NC_CDDIFF_VALUES,description="Cant Deficiency SSP category",category="packet",)

NC_CDTRAIN = ERTMSField(name="NC_CDTRAIN",bits=ertms_value.NC_CDTRAIN_BITS,
    values=ertms_value.NC_CDTRAIN_VALUES,description="Cant Deficiency train category",category="packet",)

NC_DIFF = ERTMSField(name="NC_DIFF",bits=ertms_value.NC_DIFF_BITS,
    values=ertms_value.NC_DIFF_VALUES,description="Other specific SSP category",category="packet",)

NC_TRAIN = ERTMSField(name="NC_TRAIN",
    bits=ertms_value.NC_TRAIN_BITS,description="Other International Train Category (bitset)",category="packet",)

NID_BG = ERTMSField(name="NID_BG",bits=ertms_value.NID_BG_BITS,min_value=ertms_value.NID_BG_RANGE[0],
    max_value=ertms_value.NID_BG_RANGE[1],description="Identity number of the balise group",category="header",)

NID_C = ERTMSField(name="NID_C",bits=   ertms_value.NID_C_BITS,min_value=ertms_value.NID_C_RANGE[0],
    max_value=ertms_value.NID_C_RANGE[1],description="Identity number of the country or region",category="packet",)

NID_CTRACTION = ERTMSField(name="NID_CTRACTION",bits=ertms_value.NID_CTRACTION_BITS,min_value=ertms_value.NID_CTRACTION_RANGE[0],
    max_value=ertms_value.NID_CTRACTION_RANGE[1],description="Country identifier of the traction system",category="packet",)

NID_EM = ERTMSField(name="NID_EM",bits=ertms_value.NID_EM_BITS,min_value=ertms_value.NID_EM_RANGE[0],
    max_value=ertms_value.NID_EM_RANGE[1],description="Emergency message identity",category="packet",)

NID_ENGINE = ERTMSField(name="NID_ENGINE",bits=ertms_value.NID_ENGINE_BITS,min_value=ertms_value.NID_ENGINE_RANGE[0],
    max_value=ertms_value.NID_ENGINE_RANGE[1],description="Onboard ETCS identity",category="packet",)

NID_LOOP = ERTMSField(name="NID_LOOP",bits=ertms_value.NID_LOOP_BITS,min_value=ertms_value.NID_LOOP_RANGE[0],
    max_value=ertms_value.NID_LOOP_RANGE[1],description="Identity number of the loop",category="packet",)

NID_LRBG = ERTMSField(name="NID_LRBG",bits=ertms_value.NID_LRBG_BITS,min_value=ertms_value.NID_LRBG_RANGE[0],
    max_value=ertms_value.NID_LRBG_RANGE[1],description="Identity of last relevant balise group",category="packet",)

NID_LTRBG = ERTMSField(name="NID_LTRBG",bits=ertms_value.NID_LTRBG_BITS,min_value=ertms_value.NID_LTRBG_RANGE[0],
    max_value=ertms_value.NID_LTRBG_RANGE[1],description="Identity of the level 2/3 transition balise group",category="packet",)

NID_LX = ERTMSField(name="NID_LX",bits=ertms_value.NID_LX_BITS,min_value=ertms_value.NID_LX_RANGE[0],
    max_value=ertms_value.NID_LX_RANGE[1],description="Identity number of the Level Crossing",category="packet",)

NID_MESSAGE = ERTMSField(name="NID_MESSAGE",bits=ertms_value.NID_MESSAGE_BITS,min_value=ertms_value.NID_MESSAGE_RANGE[0],
    max_value=ertms_value.NID_MESSAGE_RANGE[1],description="Message identifier",category="header",)

NID_MN = ERTMSField(name="NID_MN",bits=ertms_value.NID_MN_BITS,min_value=ertms_value.NID_MN_RANGE[0],
    max_value=ertms_value.NID_MN_RANGE[1],description="Identity of Radio Network (GSM-R), BCD encoded",category="packet",)

NID_OPERATIONAL = ERTMSField(name="NID_OPERATIONAL",bits=ertms_value.NID_OPERATIONAL_BITS,min_value=ertms_value.NID_OPERATIONAL_RANGE[0],
    max_value=ertms_value.NID_OPERATIONAL_RANGE[1],description="Train running number (BCD encoded)",category="packet",)

NID_PACKET = ERTMSField(name="NID_PACKET",bits=ertms_value.NID_PACKET_BITS,min_value=ertms_value.NID_PACKET_RANGE[0],
    max_value=ertms_value.NID_PACKET_RANGE[1],description="Packet identifier",category="packet_header",)

NID_PRVLRBG = ERTMSField(name="NID_PRVLRBG",bits=ertms_value.NID_PRVLRBG_BITS,min_value=ertms_value.NID_PRVLRBG_RANGE[0],
    max_value=ertms_value.NID_PRVLRBG_RANGE[1],description="Identity of previous last relevant balise group",category="packet",)

NID_RADIO = ERTMSField(name="NID_RADIO",bits=ertms_value.NID_RADIO_BITS,min_value=ertms_value.NID_RADIO_RANGE[0],
    max_value=ertms_value.NID_RADIO_RANGE[1],description="Radio subscriber number (GSM-R), BCD encoded",category="packet",)

NID_RBC = ERTMSField(name="NID_RBC",bits=ertms_value.NID_RBC_BITS  ,min_value=ertms_value.NID_RBC_RANGE[0],
    max_value=ertms_value.NID_RBC_RANGE[1],description="RBC ETCS identity number",category="packet",)

NID_RIU = ERTMSField(name="NID_RIU",bits=ertms_value.NID_RIU_BITS,min_value=ertms_value.NID_RIU_RANGE[0],
    max_value=ertms_value.NID_RIU_RANGE[1],description="Radio Infill Unit identity number",category="packet",)

NID_NTC = ERTMSField(name="NID_NTC",bits=ertms_value.NID_NTC_BITS,min_value=ertms_value.NID_NTC_RANGE[0],
    max_value=ertms_value.NID_NTC_RANGE[1],description="National System identity",category="packet",)

NID_TEXTMESSAGE = ERTMSField(name="NID_TEXTMESSAGE",bits=ertms_value.NID_TEXTMESSAGE_BITS,min_value=ertms_value.NID_TEXTMESSAGE_RANGE[0],
    max_value=ertms_value.NID_TEXTMESSAGE_RANGE[1],description="Text message identifier",category="packet",)

NID_TSR = ERTMSField(name="NID_TSR",bits=ertms_value.NID_TSR_BITS,min_value=ertms_value.NID_TSR_RANGE[0],
    max_value=ertms_value.NID_TSR_RANGE[1],description="Identity number of Temporary Speed Restriction",category="packet",)

NID_VBCMK = ERTMSField(name="NID_VBCMK",bits=ertms_value.NID_VBCMK_BITS,min_value=ertms_value.NID_VBCMK_RANGE[0],
    max_value=ertms_value.NID_VBCMK_RANGE[1],description="Marker for Virtual Balise Cover",category="packet",)

NID_XUSER = ERTMSField(name="NID_XUSER",bits=ertms_value.NID_XUSER_BITS,
    min_value=ertms_value.NID_XUSER_RANGE[0],max_value=ertms_value.NID_XUSER_RANGE[1],description="Identity of user system",category="packet",)

Q_ASPECT = ERTMSField(name="Q_ASPECT",bits=ertms_value.Q_ASPECT_BITS,
    values=ertms_value.Q_ASPECT_VALUES,description="Aspect of danger for shunting signal",category="packet",)

Q_CONFTEXTDISPLAY = ERTMSField(name="Q_CONF_TEXTDISPLAY",bits=ertms_value.Q_CONF_TEXTDISPLAY_BITS,
    values=ertms_value.Q_CONF_TEXTDISPLAY_VALUES,description="Qualifier for text confirmation versus end of text display",category="packet",)

Q_DANGERPOINT = ERTMSField(name="Q_DANGERPOINT",bits=ertms_value.Q_DANGERPOINT_BITS,
    values=ertms_value.Q_DANGERPOINT_VALUES,description="Qualifier for danger point description",category="packet",)

Q_DIFF = ERTMSField(name="Q_DIFF",bits=ertms_value.Q_DIFF_BITS,
    values=ertms_value.Q_DIFF_VALUES,description="Qualifier for specific SSP categories",category="packet",)

Q_DIR = ERTMSField(name="Q_DIR",bits=ertms_value.Q_DIR_BITS,
    values=ertms_value.Q_DIR_VALUES,description="Validity direction of transmitted data",category="packet",)

Q_DIRLRBG = ERTMSField(name="Q_DIRLRBG",bits=ertms_value.Q_DIRLRBG_BITS,values=ertms_value.Q_DIRLRBG_VALUES,
    description="Orientation of the train in relation to the direction of the LRBG",category="packet",)

Q_DIRTRAIN = ERTMSField(name="Q_DIRTRAIN",bits=ertms_value.Q_DIRTRAIN_BITS,values=ertms_value.Q_DIRTRAIN_VALUES,
    description="Direction of train movement in relation to the LRBG orientation",category="packet",)

Q_DLRBG = ERTMSField(name="Q_DLRBG",bits=ertms_value.Q_DLRBG_BITS,values=ertms_value.Q_DLRBG_VALUES,
    description="Qualifier telling on which side of the LRBG the estimated front end is",category="packet",)

Q_EMERGENCYSTOP = ERTMSField(name="Q_EMERGENCYSTOP",bits=ertms_value.Q_EMERGENCYSTOP_BITS,values=ertms_value.Q_EMERGENCYSTOP_VALUES  ,
    description="Qualifier for emergency stop acknowledgement",category="packet",)

Q_ENDTIMER = ERTMSField(name="Q_ENDTIMER",bits=ertms_value.Q_ENDTIMER_BITS,values=ertms_value.Q_ENDTIMER_VALUES,
    description="Qualifier for end section timer information",category="packet",)

Q_FRONT = ERTMSField(name="Q_FRONT",bits=ertms_value.Q_FRONT_BITS,
    values=ertms_value.Q_FRONT_VALUES,description="Qualifier for validity and point of profile element",category="packet",)

Q_GDIR = ERTMSField(name="Q_GDIR",bits=ertms_value.Q_GDIR_BITS,
    values=ertms_value.Q_GDIR_VALUES,description="Qualifier for gradient slope",category="packet",)

Q_INFILL = ERTMSField(name="Q_INFILL",bits=ertms_value.Q_INFILL_BITS,values=ertms_value.Q_INFILL_VALUES,
    description="Qualifier for entering or exiting the radio infill area",category="packet",)

Q_LENGTH = ERTMSField(name="Q_LENGTH",bits=ertms_value.Q_LENGTH_BITS,values=ertms_value.Q_LENGTH_VALUES,
    description="Qualifier for train integrity status",category="packet",)

Q_LGTLOC = ERTMSField(name="Q_LGTLOC",bits=ertms_value.Q_LGTLOC_BITS ,values=ertms_value.Q_LGTLOC_VALUES,
    description="Qualifier for the specified report location",category="packet",)

Q_LINK = ERTMSField(name="Q_LINK",bits=ertms_value.Q_LINK_BITS,
    values=ertms_value.Q_LINK_VALUES,description="Link qualifier",category="packet",)

Q_LOCACC = ERTMSField(name="Q_LOCACC",bits=ertms_value.Q_LOCACC_BITS,min_value=ertms_value.Q_LOCACC_RANGE[0],
    max_value=ertms_value.Q_LOCACC_RANGE[1],description="Accuracy of the balise location (± meters)",category="packet",)

Q_LINKORIENTATION = ERTMSField(name="Q_LINKORIENTATION",bits=ertms_value.Q_LINKORIENTATION_BITS,values=ertms_value.Q_LINKORIENTATION_VALUES,
    description="Qualifier for the direction of the linked balise group",category="packet",)

Q_LINKREACTION = ERTMSField(name="Q_LINKREACTION",bits=ertms_value.Q_LINKREACTION_BITS,
    values=ertms_value.Q_LINKREACTION_VALUES,description="Qualifier for linking reaction",category="packet",)

Q_LOOPDIR = ERTMSField(name="Q_LOOPDIR",bits=ertms_value.Q_LOOPDIR_BITS,
    values=ertms_value.Q_LOOPDIR_VALUES,description="Qualifier to indicate the direction of the loop",category="packet",)

Q_LSSMA = ERTMSField(name="Q_LSSMA",bits=ertms_value.Q_LSSMA_BITS,
    values=ertms_value.Q_LSSMA_VALUES,description="Qualifier for the LSSMA display",category="packet",)

Q_LXSTATUS = ERTMSField(name="Q_LXSTATUS",bits=ertms_value.Q_LXSTATUS_BITS,
    values=ertms_value.Q_LXSTATUS_VALUES,description="LX protection status",category="packet",)

Q_MAMODE = ERTMSField(name="Q_MAMODE", bits=ertms_value.Q_MAMODE_BITS,values=ertms_value.Q_MAMODE_VALUES,
                    description="Qualifier to indicate the supervision of the beginning of the  mode profile",category="packet",  )

Q_MARQSTREASON = ERTMSField(name="Q_MARQSTREASON",bits=ertms_value.Q_MARQSTREASON_BITS,
    description="Reason for MA request sent (bitset)",category="packet",)

Q_MEDIA = ERTMSField(name="Q_MEDIA",bits=ertms_value.Q_MEDIA_BITS,
    values=ertms_value.Q_MEDIA_VALUES,description="Qualifier to indicate the type of media",category="header",)

Q_MPOSITION = ERTMSField(name="Q_MPOSITION",bits=ertms_value.Q_MPOSITION_BITS,values=ertms_value.Q_MPOSITION_VALUES,
    description="Qualifier for track kilometre direction",category="packet",)

Q_NEWCOUNTRY = ERTMSField(name="Q_NEWCOUNTRY",bits=ertms_value.Q_NEWCOUNTRY_BITS,values=ertms_value.Q_NEWCOUNTRY_VALUES,
    description="Qualifier indicating whether the next balise group is in a new country",category="packet",)

Q_NVDRIVER_ADHES = ERTMSField(name="Q_NVDRIVER_ADHES",bits=ertms_value.Q_NVDRIVER_ADHES_BITS,values=ertms_value.Q_NVDRIVER_ADHES_VALUES,
    description="Qualifier allowing the driver to modify the trackside adhesion factor",category="national_value",)

Q_NVEMRRLS = ERTMSField(name="Q_NVEMRRLS",bits=ertms_value.Q_NVEMRRLS_BITS,values=ertms_value.Q_NVEMRRLS_VALUES,
    description="Qualifier for emergency brake release",category="national_value",)

Q_NVGUPERM = ERTMSField(name="Q_NVGUPERM",bits=ertms_value.Q_NVGUPERM_BITS,values=ertms_value.Q_NVGUPERM_VALUES,
    description="Permission to use the guidance curve",category="national_value",)

Q_NVINHSMICPERM = ERTMSField(name="Q_NVINHSMICPERM",bits=ertms_value.Q_NVINHSMICPERM_BITS,values=ertms_value.Q_NVINHSMICPERM_VALUES,
    description="Permission to inhibit the compensation of speed measurement inaccuracy",category="national_value",)

Q_NVKINT = ERTMSField(name="Q_NVKINT",bits=ertms_value.Q_NVKINT_BITS,values=ertms_value.Q_NVKINT_VALUES,
    description="Qualifier for integrated correction factors",category="national_value",)

Q_NVKINTSET = ERTMSField(name="Q_NVKINTSET",bits=  ertms_value.Q_NVKINTSET_BITS,
    values=ertms_value.Q_NVKINTSET_VALUES,description="Type of integrated correction factor set",category="national_value",)

Q_NVLOCACC = ERTMSField(name="Q_NVLOCACC",bits=ertms_value.Q_NVLOCACC_BITS,min_value=ertms_value.Q_NVLOCACC_RANGE[0],
    max_value=ertms_value.Q_NVLOCACC_RANGE[1],description="Default accuracy of the balise location (± meters)",category="national_value",)

Q_NVSFBPERM = ERTMSField(name="Q_NVSFBPERM",bits=ertms_value.Q_NVSFBPERM_BITS,values=ertms_value.Q_NVSFBPERM_VALUES,
    description="Permission to use the service brake feedback",category="national_value",)

Q_NVSBTSPERM = ERTMSField(name="Q_NVSBTSPERM",bits=ertms_value.Q_NVSBTSPERM_BITS,
    values=ertms_value.Q_NVSBTSPERM_VALUES,description="Permission to use service brake in target speed monitoring",category="national_value",)

Q_ORIENTATION = ERTMSField(name="Q_ORIENTATION",bits=ertms_value.Q_ORIENTATION_BITS,values=ertms_value.Q_ORIENTATION_VALUES,
    description="Co-ordinate system assigned to a single balise group",category="packet",)

Q_OVERLAP = ERTMSField(name="Q_OVERLAP",bits=ertms_value.Q_OVERLAP_BITS,
    values=ertms_value.Q_OVERLAP_VALUES,description="Qualifier to tell whether there is an overlap",category="packet",)

Q_PBDSR = ERTMSField(name="Q_PBDSR",bits=ertms_value,values=ertms_value.Q_PBDSR_VALUES,
    description="Qualifier for permitted braking distance",category="packet",)

Q_PLATFORM = ERTMSField(name="Q_PLATFORM",bits=ertms_value.Q_PLATFORM_BITS,values=ertms_value.Q_PLATFORM_VALUES,
    description="Platform position relative to authorised movement",category="packet",)

Q_RBC = ERTMSField(name="Q_RBC",bits=ertms_value.Q_RBC_BITS,values=ertms_value.Q_RBC_VALUES,
    description="Qualifier for communication session order with RBC",category="packet",)

Q_RIU = ERTMSField(name="Q_RIU",bits=ertms_value.Q_RIU_BITS,values=ertms_value.Q_RIU_VALUES,
    description="Qualifier for communication session order with RIU",category="packet",)

Q_SCALE = ERTMSField(name="Q_SCALE",bits=ertms_value.Q_SCALE_BITS,values=ertms_value.Q_SCALE_VALUES,
    description="Qualifier for the distance scale",category="packet",)

Q_SECTIONTIMER = ERTMSField(name="Q_SECTIONTIMER",bits=ertms_value.Q_SECTIONTIMER_BITS,values=ertms_value.Q_SECTIONTIMER_VALUES,
    description="Qualifier to indicate whether there is a Section Time-Out",category="packet",)

Q_SLEEPSESSION = ERTMSField(name="Q_SLEEPSESSION",bits=ertms_value.Q_SLEEPSESSION_BITS,values=ertms_value.Q_SLEEPSESSION_VALUES,
    description="Session management for sleeping equipment",category="packet",)

Q_SRSTOP = ERTMSField(name="Q_SRSTOP",bits=ertms_value.Q_SRSTOP_BITS,values=ertms_value.Q_SRSTOP_VALUES,
    description="Stop or go in Staff Responsible mode",category="packet",)

Q_SSCODE = ERTMSField(name="Q_SSCODE",bits=ertms_value.Q_SSCODE_BITS,
    values=ertms_value.Q_SSCODE_VALUES,description="Spread Spectrum Code for Euroloop",category="packet",)

Q_STATUS = ERTMSField(name="Q_STATUS",bits=ertms_value.Q_STATUS_BITS,values=ertms_value.Q_STATUS_VALUES,
    description="Status of SoM position report",category="packet",)

Q_STOPLX = ERTMSField(name="Q_STOPLX",bits=ertms_value.Q_STOPLX_BITS,values=ertms_value.Q_STOPLX_VALUES,
    description="Qualifier for stopping in rear of the level crossing",category="packet",)

Q_SUITABILITY = ERTMSField(name="Q_SUITABILITY",bits=ertms_value.Q_SUITABILITY_BITS,values=ertms_value.Q_SUITABILITY_VALUES,
    description="Type of route suitability data",category="packet",)

Q_TEXT = ERTMSField(name="Q_TEXT",bits=ertms_value.Q_TEXT_BITS,values=ertms_value.Q_TEXT_VALUES,
    description="Fixed message to be displayed",category="packet",)

Q_TEXTCLASS = ERTMSField(name="Q_TEXTCLASS",bits=ertms_value.Q_TEXTCLASS_BITS,
    values=ertms_value.Q_TEXTCLASS_VALUES,description="Class of message to be displayed",category="packet",)

Q_TEXTCONFIRM = ERTMSField(name="Q_TEXTCONFIRM",bits=ertms_value.Q_TEXTCONFIRM_BITS,
    values=ertms_value.Q_TEXTCONFIRM_VALUES,description="Qualifier for text confirmation", category="packet",)

Q_TEXTDISPLAY = ERTMSField(name="Q_TEXTDISPLAY",bits=ertms_value.Q_TEXTDISPLAY_BITS,
    values=ertms_value.Q_TEXTDISPLAY_VALUES,description="Qualifier for the combination of text message events",category="packet",)

Q_TEXTREPORT = ERTMSField(name="Q_TEXTREPORT",bits=ertms_value.Q_TEXTREPORT_BITS,values=ertms_value.Q_TEXTREPORT_VALUES,
    description="Qualifier for reporting acknowledgement of text by driver",category="packet",)

Q_TRACKINIT = ERTMSField(name="Q_TRACKINIT",bits=ertms_value.Q_TRACKINIT_BITS,values=ertms_value.Q_TRACKINIT_VALUES,
    description="Qualifier for resuming initial states of the track description",category="packet",)

Q_UPDOWN = ERTMSField(name="Q_UPDOWN",bits=ertms_value.Q_UPDOWN_BITS  ,values=ertms_value.Q_UPDOWN_VALUES,
    description="Balise telegram transmission direction",category="header",)

Q_VBCO = ERTMSField(name="Q_VBCO",bits=ertms_value.Q_VBCO_BITS,values=ertms_value.Q_VBCO_VALUES,
    description="Qualifier for Virtual Balise Cover order",category="packet",)

T_CYCLOC = ERTMSField(name="T_CYCLOC",bits=ertms_value.T_CYCLOC_BITS,min_value=ertms_value.T_CYCLOC_RANGE[0],
    max_value=ertms_value.T_CYCLOC_RANGE[1],description="Time interval between two position reports sent by the train",category="packet",)

T_CYCRQST = ERTMSField(name="T_CYCRQST",bits=ertms_value.T_CYCRQST_BITS,min_value=ertms_value.T_CYCRQST_RANGE[0],
    max_value=ertms_value.T_CYCRQST_RANGE[1],description="Time between two cyclic requests for a Movement Authority",category="packet",)

T_LSSMA = ERTMSField(name="T_LSSMA",bits=ertms_value.T_LSSMA_BITS,min_value=ertms_value.T_LSSMA_RANGE[0],
    max_value=ertms_value.T_LSSMA_RANGE[1],description="Delay to toggle on the LSSMA display",category="packet",)

T_ENDTIMER = ERTMSField(name="T_ENDTIMER",bits=ertms_value.T_ENDTIMER_BITS,min_value=ertms_value.T_ENDTIMER_RANGE[0],
    max_value=ertms_value.T_ENDTIMER_RANGE[1],description="Validity time for the End section in the Movement Authority",category="packet",)

T_EMA = ERTMSField(name="T_EMA",bits=ertms_value.T_EMA_BITS,
    min_value=ertms_value.T_EMA_RANGE[0],max_value=ertms_value.T_EMA_RANGE[1],
    description="Validity time for the target speed at the End of Movement Authority",category="packet",)

T_MAR = ERTMSField(name="T_MAR",bits=ertms_value.T_MAR_BITS,min_value=ertms_value.T_MAR_RANGE[0],
    max_value=ertms_value.T_MAR_RANGE[1],description="Time before reaching the perturbation location",category="packet",)

T_NVCONTACT = ERTMSField(name="T_NVCONTACT",bits=ertms_value.T_NVCONTACT_BITS,min_value=ertms_value.T_NVCONTACT_RANGE[0],
    max_value=ertms_value.T_NVCONTACT_RANGE[1],description="Maximum time without receiving a safe message",category="national_value",)

T_NVOVTRP = ERTMSField(name="T_NVOVTRP",bits=ertms_value.T_NVOTRP_BITS,min_value=ertms_value.T_NVOTRP_RANGE[0],
    max_value=ertms_value.T_NVOTRP_RANGE[1],description="Maximum time for overriding the train trip",category="national_value",)

T_OL = ERTMSField(name="T_OL",bits=ertms_value.T_OL_BITS,min_value=ertms_value.T_OL_RANGE[0],
    max_value=ertms_value.T_OL_RANGE[1],description="Overlap validity time",category="packet",)

T_SECTIONTIMER = ERTMSField(name="T_SECTIONTIMER",bits=ertms_value.T_SECTIONTIMER_BITS,min_value=ertms_value.T_SECTIONTIMER_RANGE[0],
    max_value=ertms_value.T_SECTIONTIMER_RANGE[1],description="Validity time of a section in the Movement Authority",category="packet",)

T_TEXTDISPLAY = ERTMSField(name="T_TEXTDISPLAY",bits=ertms_value.T_TEXTDISPLAY_BITS,
    min_value=ertms_value.T_TEXTDISPLAY_RANGE[0],max_value=ertms_value.T_TEXTDISPLAY_RANGE[1],description="Duration for which a text shall be displayed",category="packet",)

T_TIMEOUTRQST = ERTMSField(name="T_TIMEOUTRQST",bits=ertms_value.T_TIMEOUTRQST_BITS,min_value=ertms_value.T_TIMEOUTRQST_RANGE[0],
    max_value=ertms_value.T_TIMEOUTRQST_RANGE[1],description="Time before any section timer or LOA speed timer expires",category="packet",)

T_TRAIN = ERTMSField(name="T_TRAIN",bits=ertms_value.T_TRAIN_BITS,min_value=ertms_value.T_TRAIN_RANGE[0],
    max_value=ertms_value.T_TRAIN_RANGE[1],description="Trainborne clock time at which the message is sent",category="packet",)

T_VBC = ERTMSField(name="T_VBC",bits=ertms_value.T_VBC_BITS,min_value=ertms_value.T_VBC_RANGE[0],
    max_value=ertms_value.T_VBC_RANGE[1],description="Validity period of the Virtual Balise Cover",category="packet",)

V_AXLELOAD = ERTMSField(name="V_AXLELOAD",bits=ertms_value.V_AXLELOAD_BITS,min_value=ertms_value.V_AXLELOAD_RANGE[0],
    max_value=ertms_value.V_AXLELOAD_RANGE[1],description="Speed restriction related to axle load",category="packet",)

V_DIFF = ERTMSField(name="V_DIFF",bits=ertms_value.V_DIFF_BITS,min_value=ertms_value.V_DIFF_RANGE[0],
    max_value=ertms_value.V_DIFF_RANGE[1],description="Absolute positive speed associated to a train category",category="packet",)

V_EMA = ERTMSField(name="V_EMA",bits=ertms_value.V_EMA_BITS,min_value=ertms_value.V_EMA_RANGE[0],
    max_value=ertms_value.V_EMA_RANGE[1],description="Permitted speed at the End of Movement Authority",category="packet",)

V_LX = ERTMSField(name="V_LX",bits=ertms_value.V_LX_BITS,min_value=ertms_value.V_LX_RANGE[0],
    max_value=ertms_value.V_LX_RANGE[1],description="Permitted speed for level crossing when not protected",category="packet",)

V_MAIN = ERTMSField(name="V_MAIN",bits=ertms_value.V_MAIN_BITS,min_value=ertms_value.V_MAIN_RANGE[0],
    max_value=ertms_value.V_MAIN_RANGE[1],description="Signalling related speed restriction (0 = Trip order)",category="packet",)

V_MAMODE = ERTMSField(name="V_MAMODE",bits=ertms_value.V_MAMODE_BITS,min_value=ertms_value.V_MAMODE_RANGE[0],
    max_value=ertms_value.V_MAMODE_RANGE[1],description="Required mode related speed (127 = use national value)",category="packet",)

V_MAXTRAIN = ERTMSField(name="V_MAXTRAIN",bits=ertms_value.V_MAXTRAIN_BITS,min_value=ertms_value.V_MAXTRAIN_RANGE[0],
    max_value=ertms_value.V_MAXTRAIN_RANGE[1],description="Maximum train speed",category="packet",)

V_NVALLOWOVTRP = ERTMSField(name="V_NVALLOWOVTRP",bits=ertms_value.V_NVALLOWTRP_BITS,min_value=ertms_value.V_NVALLOWTRP_RANGE[0],
    max_value=ertms_value.V_NVALLOWTRP_RANGE[1],description="Speed limit allowing the driver to select the override function",category="national_value",)

V_NVKVINT = ERTMSField(name="V_NVKVINT",bits=ertms_value.V_NVKVINT_BITS,min_value=ertms_value.V_NVKVINT_RANGE[0],
    max_value=ertms_value.V_NVKVINT_RANGE[1],description="Speed step used to define the integrated correction factor Kv",category="national_value",)

V_NVLIMSUPERV = ERTMSField(name="V_NVLIMSUPERV",bits=ertms_value.V_NVLIMSUPERV_BITS,min_value=ertms_value.V_NVLIMSUPERV_RANGE[0],
    max_value=ertms_value.V_NVLIMSUPERV_RANGE[1],description="Speed limit for supervision of train speed",category="national_value",)

V_NVONSIGHT = ERTMSField(name="V_NVONSIGHT",bits=ertms_value.V_NVONSIGHT_BITS,min_value=ertms_value.V_NVONSIGHT_RANGE[0],
    max_value=ertms_value.V_NVONSIGHT_RANGE[1],description="Speed limit for supervision of train speed in On Sight mode",category="national_value",)

V_NVSUPOVTRP  = ERTMSField(name="V_NVSUPOVTRP ",bits=ertms_value.V_NVSUPVTRP_BITS,min_value=ertms_value.V_NVSUPVTRP_RANGE[0],
    max_value=ertms_value.V_NVSUPVTRP_RANGE[1],description="Speed limit for supervision of train speed in Trip mode",category="national_value",)

V_NVREL = ERTMSField(name="V_NVREL",bits=ertms_value.V_NVREL_BITS,min_value=ertms_value.V_NVREL_RANGE[0],
    max_value=ertms_value.V_NVREL_RANGE[1],description="Speed step used to define the release speed for service brake intervention",category="national_value",)

V_NVSHUNT = ERTMSField(name="V_NVSHUNT",bits=ertms_value.V_NVSHUNT_BITS,min_value=ertms_value.V_NVSHUNT_RANGE[0],
    max_value=ertms_value.V_NVSHUNT_RANGE[1],description="Speed step used to define the shunting speed",category="national_value",)

V_NVSTFF = ERTMSField(name="V_NVSTFF",bits=ertms_value.V_NVSTFF_BITS,min_value=ertms_value.V_NVSTFF_RANGE[0],
    max_value=ertms_value.V_NVSTFF_RANGE[1],description="Speed step used to define the speed for staff responsible mode",category="national_value",)

V_NVUNFIT = ERTMSField(name="V_NVUNFIT",bits=ertms_value.V_NVUNFIT_BITS,min_value=ertms_value.V_NVUNFIT_RANGE[0],
    max_value=ertms_value.V_NVUNFIT_RANGE[1],description="Speed step used to define the speed for unfit to drive",category="national_value",)

V_RELEASEDP = ERTMSField(name="V_RELEASEDP",bits=ertms_value.V_RELEASEDP_BITS,min_value=ertms_value.V_RELEASEDP_RANGE[0],
    max_value=ertms_value.V_RELEASEDP_RANGE[1],description="Release speed for service brake intervention",category="packet",)

V_RELEASEOL = ERTMSField(name="V_RELEASEOL",bits=ertms_value.V_RELEASEOL_BITS,min_value=ertms_value.V_RELEASEOL_RANGE[0],
    max_value=ertms_value.V_RELEASEOL_RANGE[1],description="Release speed for overspeed",category="packet",)

V_REVERSE = ERTMSField(name="V_REVERSE",bits=ertms_value.V_REVERSE_BITS,min_value=ertms_value.V_REVERSE_RANGE[0],
    max_value=ertms_value.V_REVERSE_RANGE[1],description="Permitted reverse speed",category="packet",)

V_STATIC = ERTMSField(name="V_STATIC",bits=ertms_value.V_STATIC_BITS,min_value=ertms_value.V_STATIC_RANGE[0],
    max_value=ertms_value.V_STATIC_RANGE[1],description="Static speed restriction",category="packet",)

V_TRAIN = ERTMSField(name="V_TRAIN",bits=ertms_value.V_TRAIN_BITS,min_value=ertms_value.V_TRAIN_RANGE[0],
    max_value=ertms_value.V_TRAIN_RANGE[1],description="Current train speed",category="packet",)

V_TSR = ERTMSField(name="V_TSR",bits=ertms_value.V_TSR_BITS,min_value=ertms_value.V_TSR_RANGE[0],
    max_value=ertms_value.V_TSR_RANGE[1],description="Temporary speed restriction",category="packet",)

X_TEXT = ERTMSField(name="X_TEXT",bits=ertms_value.X_TEXT_BITS,description="Text message content",category="packet",)



TELEGRAM_HEADER_FIELDS = [
    Q_UPDOWN,
    M_VERSION,
    Q_MEDIA,
    N_PIG,
    N_TOTAL,
    M_DUP,
    M_MCOUNT,
    NID_C,
    NID_BG,
    Q_LINK,
]



