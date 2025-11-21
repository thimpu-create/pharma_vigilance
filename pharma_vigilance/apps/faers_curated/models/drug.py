from django.db import models
from .case import Case

class Drug(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name="drugs")

    drug_name = models.CharField(max_length=255)
    generic_name = models.CharField(max_length=255, blank=True, null=True)
    role = models.CharField(max_length=20)  # PS, SS, C, I

    therapy_start = models.DateField(blank=True, null=True)
    therapy_end = models.DateField(blank=True, null=True)

    rechallenge = models.CharField(max_length=10, blank=True, null=True)

    def __str__(self):
        return self.drug_name
