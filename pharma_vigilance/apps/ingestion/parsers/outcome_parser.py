from .base_parser import BaseFAERSParser

class OutcomeParser(BaseFAERSParser):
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


    OUTCOME_MAP = {
        "DE": "death",
        "HO": "hospitalization",
        "DS": "disability",
        "LT": "life_threatening",
        "OT": "other",
    }

    def map_row(self, row):
        outc = (row.get("outc_cod", "") or "").strip()

        # Map outcome flag
        flags = {
            "death": False,
            "hospitalization": False,
            "disability": False,
            "life_threatening": False,
            "other": False,
        }

        field = self.OUTCOME_MAP.get(outc)
        if field:
            flags[field] = True

        return {
            "primaryid": int(row.get("primaryid", 0)),
            "caseid": int(row.get("caseid", 0)),
            **flags,
        }
