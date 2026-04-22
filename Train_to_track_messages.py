# --- DECODIFICA RADIOMESAGGI TRAIN TO TRACK
import Decodifica_Hex_to_Bin as DHTB

def Msg_129(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24)
        #Manca il pacchetto 0/1 e poi il pacchetto dei train data
      }

def Msg_130(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24)
        #Manca il pacchetto 0/1
      }

def Msg_132(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24),
        "Q_MARQSTREASON": DHTB.get_bits(current_bits, 74, 5)
          #Manca il pacchetto 0/1 e poi i pacchetti opzionali
      }

def Msg_136(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24)
          #Manca il pacchetto 0/1 e poi i pacchetti opzionali
      }

def Msg_137(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24),
        "T_TRAIN": DHTB.get_bits(current_bits, 74, 32), # Time stamp contained in the request.
          #Manca il pacchetto 0/1
      }

def Msg_138(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24),
        "T_TRAIN": DHTB.get_bits(current_bits, 74, 32), # Time stamp contained in the request.
          #Manca il pacchetto 0/1
      }

def Msg_146(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24),
        "T_TRAIN": DHTB.get_bits(current_bits, 74, 32), # Time stamp contained in the request.
      }

def Msg_147(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24),
        "NID_EM": DHTB.get_bits(current_bits, 74, 4), # Identification Number of the acknowledged Emergency Message.
        "Q_EMERGENCYSTOP ": DHTB.get_bits(current_bits, 78, 2),
          #Manca il pacchetto 0/1
      }

def Msg_149(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24)
          #Manca il pacchetto 0/1
      }

def Msg_150(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24)
          #Manca il pacchetto 0/1
      }

def Msg_153(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24),
        "NID_C": DHTB.get_bits(current_bits, 74, 10),
        "NID_BG": DHTB.get_bits(current_bits, 84, 14),
        "Q_INFILL": DHTB.get_bits(current_bits, 98 ,1),        
          #Manca il pacchetto 0/1
      }

def Msg_154(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24)
      }

def Msg_155(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24)
      }

def Msg_156(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24)
      }

def Msg_157(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24),
        "Q_STATUS": DHTB.get_bits(current_bits, 74, 2)
   #Manca il pacchetto 0/1 e poi i pacchetti opzionali       
      }

def Msg_158(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24),
        "NID_TEXTMESSAGE": DHTB.get_bits(current_bits, 74, 8)
   #Manca il pacchetto 0/1     
      }

def Msg_159(current_bits):
      return {
        "NID_MESSAGE": DHTB.get_bits(current_bits, 0, 8),
        "L_MESSAGE": DHTB.get_bits(current_bits, 8, 10),
        "T_TRAIN": DHTB.get_bits(current_bits, 18, 32),
        "NID_ENGINE": DHTB.get_bits(current_bits, 50, 24),
   #Manca il pacchetto 2
      }

