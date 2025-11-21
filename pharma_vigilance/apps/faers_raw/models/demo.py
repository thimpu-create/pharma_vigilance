from django.db import models

class RawDemo(models.Model):
    primaryid = models.BigIntegerField()
    caseid = models.BigIntegerField()
    caseversion = models.IntegerField(null=True, blank=True)

    i_f_code = models.CharField(max_length=10, null=True, blank=True)
    event_dt = models.DateField(null=True, blank=True)
    mfr_dt = models.DateField(null=True, blank=True)
    init_fda_dt = models.DateField(null=True, blank=True)
    fda_dt = models.DateField(null=True, blank=True)

    rept_cod = models.CharField(max_length=10, null=True, blank=True)
    auth_num = models.CharField(max_length=50, null=True, blank=True)

    age_grp = models.CharField(max_length=10, null=True, blank=True)
    sex = models.CharField(max_length=10, null=True, blank=True)
    e_sub = models.CharField(max_length=5, null=True, blank=True)

    wt = models.FloatField(null=True, blank=True)
    wt_cod = models.CharField(max_length=10, null=True, blank=True)

    rept_dt = models.DateField(null=True, blank=True)
    to_mfr = models.CharField(max_length=10, null=True, blank=True)

    occp_cod = models.CharField(max_length=100, null=True, blank=True)
    reporter_country = models.CharField(max_length=100, null=True, blank=True)
    occr_country = models.CharField(max_length=100, null=True, blank=True)

    # Report metadata for deduplication
    report_year = models.IntegerField()
    report_quarter = models.IntegerField()

    class Meta:
        unique_together = (
            "primaryid",
            "report_year",
            "report_quarter",
        )