from .base_parser import BaseFAERSParser
from datetime import datetime

class DemoParser(BaseFAERSParser):

    def _to_date(self, value):
        value = str(value).strip()
        if not value or value in ("NaN", "UNK"):
            return None
        try:
            return datetime.strptime(value, "%Y%m%d").date()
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
            "primaryid": self._to_int(row.get("primaryid")),
            "caseid": self._to_int(row.get("caseid")),
            "caseversion": self._to_int(row.get("caseversion")),

            "i_f_code": row.get("i_f_code") or None,
            "event_dt": self._to_date(row.get("event_dt")),
            "mfr_dt": self._to_date(row.get("mfr_dt")),
            "init_fda_dt": self._to_date(row.get("init_fda_dt")),
            "fda_dt": self._to_date(row.get("fda_dt")),

            "rept_cod": row.get("rept_cod") or None,
            "auth_num": row.get("auth_num") or None,

            "age_grp": row.get("age_grp") or None,
            "sex": row.get("sex") or None,
            "e_sub": row.get("e_sub") or None,

            "wt": self._to_float(row.get("wt")),
            "wt_cod": row.get("wt_cod") or None,

            "rept_dt": self._to_date(row.get("rept_dt")),
            "to_mfr": row.get("to_mfr") or None,

            "occp_cod": row.get("occp_cod") or None,
            "reporter_country": row.get("reporter_country") or None,
            "occr_country": row.get("occr_country") or None,

            "report_year": self.context["report_year"],
            "report_quarter": self.context["report_quarter"],
        }
