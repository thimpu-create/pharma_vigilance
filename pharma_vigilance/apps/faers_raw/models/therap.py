from django.db import models

class RawTher(models.Model):
    primaryid = models.BigIntegerField()
    caseid = models.BigIntegerField()
    drug_seq = models.IntegerField(blank=True, null=True)  # from DSG_DRUG_SEQ

    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    duration = models.IntegerField(blank=True, null=True)

    report_year = models.IntegerField(null=True, blank=True)
    report_quarter = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = (
            "primaryid",
            "drug_seq",
            "start_date",
            "report_year",
            "report_quarter",
        )
        indexes = [
            models.Index(fields=["primaryid"]),
            models.Index(fields=["caseid"]),
            models.Index(fields=["drug_seq"]),
            models.Index(fields=["start_date"]),
        ]

    def __str__(self):
        return f"{self.primaryid} - Seq {self.drug_seq}"
