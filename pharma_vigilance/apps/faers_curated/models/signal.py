from django.db import models

class Signal(models.Model):
    drug_name = models.CharField(max_length=255)
    pt = models.CharField(max_length=255)

    n11 = models.IntegerField()  # drug + event
    n10 = models.IntegerField()  # drug + no event
    n01 = models.IntegerField()  # no drug + event
    n00 = models.IntegerField()  # no drug + no event

    prr = models.FloatField()
    ror = models.FloatField()
    chi_square = models.FloatField()

    detected_on = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.drug_name} – {self.pt}"
