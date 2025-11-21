from django.db import models

class RawDrug(models.Model):
    primaryid = models.BigIntegerField()
    caseid = models.BigIntegerField()
    drugname = models.CharField(max_length=255)
    role_cod = models.CharField(max_length=5)
    dose_vbm = models.CharField(max_length=255, blank=True, null=True)
    therapy_start = models.DateField(blank=True, null=True)
    therapy_end = models.DateField(blank=True, null=True)
    rechallenge = models.CharField(max_length=10, blank=True, null=True)
    report_year = models.IntegerField(null=True, blank=True)
    report_quarter = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = (
            "primaryid",
            "drugname",
            "role_cod",
            "report_year",
            "report_quarter",
        )