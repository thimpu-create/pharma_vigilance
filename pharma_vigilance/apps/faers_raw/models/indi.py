from django.db import models

class RawIndi(models.Model):
    primaryid = models.BigIntegerField()
    caseid = models.BigIntegerField()
    indi_drug_seq = models.IntegerField(null=True, blank=True)
    indi_pt = models.CharField(max_length=255, null=True, blank=True)

    report_year = models.IntegerField(null=True, blank=True)
    report_quarter = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = (
            "primaryid",
            "indi_drug_seq",
            "indi_pt",
            "report_year",
            "report_quarter",
        )
