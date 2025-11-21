from .base_parser import BaseFAERSParser

class RpsrParser(BaseFAERSParser):
    """
    Parser for RPSR.txt (reporter information)
    Maps FAERS RPSR columns -> RawRpsr model fields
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
            "reporter_type": (row.get("rpsr_cod", "") or "").strip() or None,
        }
