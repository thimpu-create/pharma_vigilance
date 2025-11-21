from django.db import models
from .case import Case

class Reaction(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name="reactions")

    pt = models.CharField(max_length=255)   # Preferred Term
    soc = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.pt
