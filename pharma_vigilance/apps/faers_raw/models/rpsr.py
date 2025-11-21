from django.db import models 

class RawRpsr(models.Model):
    primaryid = models.BigIntegerField()
    caseid = models.BigIntegerField()
    reporter_type = models.CharField(max_length=50, blank=True, null=True)

    report_year = models.IntegerField(null=True, blank=True)
    report_quarter = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = (
            "primaryid",
            "reporter_type",
            "report_year",
            "report_quarter",
        )
        indexes = [
            models.Index(fields=["primaryid"]),
            models.Index(fields=["caseid"]),
            models.Index(fields=["reporter_type"]),
        ]

    def __str__(self):
        return f"{self.primaryid} - {self.reporter_type}"