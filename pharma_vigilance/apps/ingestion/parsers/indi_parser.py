from .base_parser import BaseFAERSParser

class IndiParser(BaseFAERSParser):
    """
    Parser for INDI.txt (Indication file)
    """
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
            "indi_drug_seq": self._to_int(row.get("indi_drug_seg", 0)),
            "indi_pt": (row.get("indi_pt", "") or "").strip(),
        }
