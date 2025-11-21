from .base_parser import BaseFAERSParser
from datetime import datetime

class DrugParser(BaseFAERSParser):
    """
    Parser for DRUG.txt (drug exposure file)
    Maps FAERS DRUG columns -> RawDrug model fields
    """

    def _to_date(self, value):
        """
        Convert FAERS date formats to Python date.
        Supports YYYYMMDD and YYYY-MM-DD.
        """
        try:
            if not value or str(value).strip() == "":
                return None

            value = str(value).strip()

            if len(value) == 8 and value.isdigit():
                return datetime.strptime(value, "%Y%m%d").date()

            return datetime.strptime(value, "%Y-%m-%d").date()

        except Exception:
            return None
    def _to_int(self, value):
        try:
            return int(value)
        except:
            return None

    def _to_float(self, value):
        try:
            return float(value)
        except:
            return None

    def map_row(self, row):
        return {
            "primaryid": self._to_int(row.get("primaryid", 0)),
            "caseid": self._to_int(row.get("caseid", 0)),
            "drugname": (row.get("drugname") or "").strip(),
            "role_cod": (row.get("role_cod") or "").strip(),
            "dose_vbm": (row.get("dose_vbm") or None),
            "therapy_start": self._to_date(row.get("THERAPY_START_DT") or row.get("THERAPY_START")),
            "therapy_end": self._to_date(row.get("THERAPY_END_DT") or row.get("THERAPY_END")),
            "rechallenge": (row.get("rechal") or None),
        }
