from django.db import models

class Case(models.Model):
    primaryid = models.BigIntegerField(unique=True)
    caseid = models.BigIntegerField()
    
    age = models.FloatField(null=True, blank=True)
    sex = models.CharField(max_length=10, blank=True, null=True)
    weight = models.FloatField(null=True, blank=True)

    country = models.CharField(max_length=100, blank=True, null=True)
    report_year = models.IntegerField()
    report_quarter = models.IntegerField()

    hospitalization = models.BooleanField(default=False)
    death = models.BooleanField(default=False)
    life_threatening = models.BooleanField(default=False)
    disability = models.BooleanField(default=False)

    ingestion_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Case {self.primaryid}"
