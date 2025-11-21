from .base_parser import BaseFAERSParser

class ReacParser(BaseFAERSParser):
    """
    Parser for REAC.txt (adverse reaction file)
    Maps FAERS REAC columns -> RawReac model fields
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
            "pt": row.get("pt", "").strip(),
            "drug_rec_act": (row.get("drug_rec_act", "") or "").strip() or None,
        }