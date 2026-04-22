from dataclasses import dataclass, field
from typing import List
import tkinter as tk
from ertms_field import TELEGRAM_HEADER_FIELDS
import ertms_message


class TelegramHeader:
    def __init__(self):
        self.values = {f.name: 0 for f in TELEGRAM_HEADER_FIELDS}

    def set(self, field_name: str, value: int):
        self.values[field_name] = value

    def get(self, field_name: str) -> int:
        return self.values.get(field_name, 0)
    

class RMCommonHeader:
    def __init__(self):
        self.values = {f.name: 0 for f in ertms_message.RADIO_COMMON_PREFIX_FIELDS}

    def set(self, field_name: str, value: int):
        self.values[field_name] = value

    def get(self, field_name: str) -> int:
        return self.values.get(field_name, 0)


@dataclass
class BGItem:
    world_m: float
    image: tk.PhotoImage
    width_m: float = 1.2
    telegram_hex: str = ""
    header: TelegramHeader = field(default_factory=TelegramHeader)
    packets: List[dict] = field(default_factory=list)


@dataclass
class RMItem:
    world_m: float
    image: tk.PhotoImage
    width_m: float = 1.2
    ente: str = "RBC 1"       
    telegram_hex: str = ""
    header: RMCommonHeader = field(default_factory=RMCommonHeader)
    packets: list = field(default_factory=list)

    # metadati RM
    nid_message: int | None = None
    version: int = 33  # Subset-026 v3.6.0
    schema: type | None = None




