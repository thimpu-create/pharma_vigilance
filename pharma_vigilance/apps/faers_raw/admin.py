from django.contrib import admin

# Register your models here.
from .models.demo import RawDemo
from .models.drug import RawDrug
from .models.indi import RawIndi
from .models.outcome import RawOutcome
from .models.reac import RawReac
from .models.rpsr import RawRpsr
from .models.therap import RawTher

admin.site.register(RawDemo)
admin.site.register(RawDrug)
admin.site.register(RawIndi)
admin.site.register(RawOutcome)
admin.site.register(RawReac)
admin.site.register(RawRpsr)
admin.site.register(RawTher)