"""Decodifica radiomessaggi (RM) con struttura diversa dalla default."""

# --- DECODIFICA RADIOMESAGGI CON STRUTTURA DIVERSA DALLA DEFAULT---
import Decodifica_Hex_to_Bin as DHTB

def Msg_2(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "M_ACK": DHTB.get_bits(current_bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(current_bits, 51, 24),
        "Q_SCALE": DHTB.get_bits(current_bits, 75, 2),
        "D_SR": DHTB.get_bits(current_bits,77, 15)
      }

def Msg_8(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "M_ACK": DHTB.get_bits(current_bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(current_bits, 51, 24),
        "T_TRAIN_ACK": DHTB.get_bits(current_bits, 75, 32),
      }
def Msg_15(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "M_ACK": DHTB.get_bits(current_bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(current_bits, 51, 24),
        "NID_EM": DHTB.get_bits(current_bits,75,4),
        "Q_SCALE": DHTB.get_bits(current_bits,79, 2),
        "D_REF": DHTB.get_bits(current_bits,81,16),
        "Q_DIR": DHTB.get_bits(current_bits,97,2 ),
        "D_EMERGENCYSTOP": DHTB.get_bits(current_bits,99,15)
      }

def Msg_16(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "M_ACK": DHTB.get_bits(current_bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(current_bits, 51, 24),
        "NID_EM": DHTB.get_bits(current_bits, 75, 4),
      }
def Msg_18(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "M_ACK": DHTB.get_bits(current_bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(current_bits, 51, 24),
        "NID_EM": DHTB.get_bits(current_bits, 75, 4),
      }
def Msg_27(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "M_ACK": DHTB.get_bits(current_bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(current_bits, 51, 24),
        "T_TRAIN_ACK": DHTB.get_bits(current_bits, 75, 32),
      }
def Msg_28(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "M_ACK": DHTB.get_bits(current_bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(current_bits, 51, 24),
        "T_TRAIN_ACK": DHTB.get_bits(current_bits, 75, 32),
      }
def Msg_32(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "M_ACK": DHTB.get_bits(current_bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(current_bits, 51, 24),
        "M_VERSION": DHTB.get_bits(current_bits, 75, 7),
      }
def Msg_33(bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(bits, 18, 32),
        "M_ACK": DHTB.get_bits(bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(bits, 51, 24),
        "Q_SCALE": DHTB.get_bits(bits, 75, 2),
        "D_REF": DHTB.get_bits(bits,77, 16),
      }
def Msg_34(bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(bits, 18, 32),
        "M_ACK": DHTB.get_bits(bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(bits, 51, 24),
        "Q_SCALE": DHTB.get_bits(bits, 75, 2),
        "D_REF": DHTB.get_bits(bits,77, 16),
        "Q_DIR": DHTB.get_bits(bits,93, 2),
        "D_TAFDISPLAY": DHTB.get_bits(bits,95 ,15),
        "L_TAFDISPLAY": DHTB.get_bits(bits, 110, 15)
      }
def Msg_45(bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(bits, 18, 32),
        "M_ACK": DHTB.get_bits(bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(bits, 51, 24),
        "Q_ORIENTATION": DHTB.get_bits(bits, 75, 1)
      }
# --- DECODIFICA RADIOMESAGGI CON STRUTTURA DEFAULT (Msg3 - Msg9 - Msg37 - Msg39 - Msg40 - Msg41 - Msg43 )---

def decode_rm_header(bits):
    return {
        "NID_MESSAGE": DHTB.get_bits(bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(bits, 18, 32),
        "M_ACK": DHTB.get_bits(bits, 50, 1),
        "NID_LRBG": DHTB.get_bits(bits, 51, 24)
    }