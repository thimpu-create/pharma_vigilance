from .base_parser import BaseFAERSParser
from datetime import datetime

class TherapParser(BaseFAERSParser):
    """
    Parser for THERAP.txt (therapy start/end dates)
    Maps FAERS THERAP columns -> RawTher model fields
    """

    def _to_date(self, value):
        if not value or str(value).strip() == "":
            return None

        value = str(value).strip()

        try:
            # YYYYMMDD
            if len(value) == 8:
                return datetime.strptime(value, "%Y%m%d").date()

            # YYYYMM → use first day of month
            if len(value) == 6:
                return datetime.strptime(value, "%Y%m",).date().replace(day=1)

            return None
        except:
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
            "drug_seq": self._to_int(row.get("dsg_drug_seq", 0)),
            "start_date": self._to_date(row.get("start_dt", "")),
            "end_date": self._to_date(row.get("end_dt", "")),
            "duration": self._to_int(row.get("dur", 0)) if row.get("dur") not in ("", None) else None,
        }
