from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
from pathlib import Path
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile

from scripts.load_faers_manual import run_etl  


@staff_member_required
def upload_faers(request):
    if request.method == "POST" and request.FILES.get("file"):
        faers_file = request.FILES["file"]

        # Save uploaded file inside media/temp/
        saved_path = default_storage.save(
            f"temp/{faers_file.name}",
            ContentFile(faers_file.read())
        )
        tmp_path = Path(default_storage.path(saved_path))

        # Run the ETL
        run_etl(tmp_path)

        return HttpResponse("FAERS ETL completed successfully!")

    return render(request, "ingestion/upload_form.html")
