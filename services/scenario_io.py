from typing import List

import pandas as pd

from models import BGItem
from services.decoder_service import decode_bg_header_from_hex


class ScenarioImportError(Exception):
    pass


COL_ENTE = "Ente"
COL_PROGRESSIVA = "Distanza Progressiva (m)"
COL_TELEGRAMMA_BG = "User bits"
COL_TELEGRAMMA_FALLBACK = "Telegramma ERTMS"


def load_bgs_from_excel(path: str, bg_image) -> List[BGItem]:
    try:
        df = pd.read_excel(path, engine="xlrd")
    except Exception as exc:
        raise ScenarioImportError(f"Errore apertura Excel: {exc}") from exc

    for col in (COL_ENTE, COL_PROGRESSIVA, COL_TELEGRAMMA_BG, COL_TELEGRAMMA_FALLBACK):
        if col not in df.columns:
            raise ScenarioImportError(f"Colonna mancante: {col}")

    bgs: List[BGItem] = []
    records = df.to_dict(orient="records")
    for row in records:
        ente = str(row.get(COL_ENTE, "")).upper()
        if "FSK" not in ente:
            continue

        try:
            world_m = float(row.get(COL_PROGRESSIVA))
        except Exception:
            continue

        telegram_hex = _extract_telegram(row)
        if not telegram_hex:
            continue

        header = decode_bg_header_from_hex(telegram_hex)
        bgs.append(
            BGItem(
                world_m=world_m,
                image=bg_image,
                width_m=1.2,
                telegram_hex=telegram_hex,
                header=header,
            )
        )
    return bgs


def _extract_telegram(row: dict) -> str:
    val_user_bits = row.get(COL_TELEGRAMMA_BG, "")
    if isinstance(val_user_bits, str) and val_user_bits.strip():
        return val_user_bits.strip()

    val_fallback = row.get(COL_TELEGRAMMA_FALLBACK, "")
    if isinstance(val_fallback, str) and val_fallback.strip():
        return val_fallback.strip()

    return ""
