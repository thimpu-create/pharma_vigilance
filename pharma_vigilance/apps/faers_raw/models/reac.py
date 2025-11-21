from django.db import models

class RawReac(models.Model):
    primaryid = models.BigIntegerField()
    caseid = models.BigIntegerField()
    pt = models.CharField(max_length=255)
    drug_rec_act = models.CharField(max_length=255, blank=True, null=True)

    # optional — SOC can be populated later using MedDRA mapping
    soc = models.CharField(max_length=255, blank=True, null=True)

    report_year = models.IntegerField(null=True, blank=True)
    report_quarter = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = (
            "primaryid",
            "pt",
            "report_year",
            "report_quarter",
        )
        indexes = [
            models.Index(fields=['primaryid']),
            models.Index(fields=['caseid']),
            models.Index(fields=['pt']),
        ]

    def __str__(self):
        return f"{self.primaryid} - {self.pt}"