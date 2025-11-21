from django.db import models 

class RawOutcome(models.Model):
    primaryid = models.BigIntegerField()
    caseid = models.BigIntegerField()

    death = models.BooleanField(default=False)
    hospitalization = models.BooleanField(default=False)
    disability = models.BooleanField(default=False)
    life_threatening = models.BooleanField(default=False)
    other = models.BooleanField(default=False)

    report_year = models.IntegerField(null=True, blank=True)
    report_quarter = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = (
            "primaryid",
            "report_year",
            "report_quarter"
        )
        indexes = [
            models.Index(fields=['primaryid']),
            models.Index(fields=['caseid']),
        ]

    def __str__(self):
        return f"{self.primaryid} - {self.caseid}"
