import zipfile
from pathlib import Path
import tempfile
import re

from apps.ingestion.parsers.demo_parser import DemoParser
from apps.ingestion.parsers.drug_parser import DrugParser
from apps.ingestion.parsers.reac_parser import ReacParser
from apps.ingestion.parsers.indi_parser import IndiParser
from apps.ingestion.parsers.therap_parser import TherapParser
from apps.ingestion.parsers.outcome_parser import OutcomeParser
from apps.ingestion.parsers.rpsr_parser import RpsrParser

from apps.faers_raw.models.demo import RawDemo
from apps.faers_raw.models.drug import RawDrug
from apps.faers_raw.models.reac import RawReac
from apps.faers_raw.models.indi import RawIndi
from apps.faers_raw.models.therap import RawTher
from apps.faers_raw.models.outcome import RawOutcome
from apps.faers_raw.models.rpsr import RawRpsr
from apps.ingestion.services.loader import bulk_insert


def detect_year_quarter(extract_dir: Path):
    """Detect FAERS year & quarter automatically from filenames."""
    for file in extract_dir.iterdir():
        name = file.name.upper()
        print(f"[DEBUG] Scanning filename for year/quarter: {name}")   # << DEBUG

        match = re.search(r'(\d{2})Q([1-4])', name)
        if match:
            year = 2000 + int(match.group(1))  # 25 → 2025
            quarter = int(match.group(2))     # Q3 → 3
            print(f"[DEBUG] Matched reporting period from {name}: {year} Q{quarter}")
            return year, quarter

    raise ValueError("Could not detect year/quarter from extracted FAERS files.")


def extract_zip(zip_path, extract_to):
    print(f"[DEBUG] Extracting ZIP: {zip_path} → {extract_to}")
    with zipfile.ZipFile(zip_path, 'r') as z:
        z.extractall(extract_to)
    print("[DEBUG] Extraction complete.")
    return Path(extract_to)


def process_file(file_path, parser_class, model_class, **context):
    """Generic processor for a TXT file with debug."""
    print(f"[DEBUG] Instantiating parser {parser_class.__name__} for file: {file_path}")

    parser = parser_class(file_path, **context)

    batch_index = 0
    for batch in parser.parse():
        batch_index += 1
        print(f"[DEBUG] Batch #{batch_index} from {file_path.name}: {len(batch)} rows")

        # print 3 sample rows
        sample_rows = batch[:3]
        print(f"[DEBUG] Sample rows from parser ({file_path.name}):")
        for row in sample_rows:
            print("       ", row)

        bulk_insert(model_class, batch)


def run_etl(zip_path):
    print("=========== FAERS ETL DEBUG MODE ===========")
    print(f"[DEBUG] Starting ETL for ZIP: {zip_path}")

    tmp_root = Path(tempfile.gettempdir())
    tmp_dir = tmp_root / "faers_extract"
    if tmp_dir.exists():
        print("[DEBUG] Cleaning old temp extraction folder...")
        import shutil
        shutil.rmtree(tmp_dir)  # remove completely
    tmp_dir.mkdir(exist_ok=True)
    # -------------------------------------------

    print(f"[DEBUG] Using fresh extraction directory: {tmp_dir}")

    extract_zip(zip_path, tmp_dir)

    # List extracted files
    print("\n[DEBUG] Extracted files:")
    all_files = list(tmp_dir.rglob("*"))
    for f in all_files:
        print(" -", f)

    # Detect reporting period
    year, quarter = detect_year_quarter(tmp_dir)
    print(f"\n[DEBUG] FINAL detected reporting period: {year} Q{quarter}\n")

    # Mapping
    files_mapping = {
        "DEMO": (DemoParser, RawDemo),
        "DRUG": (DrugParser, RawDrug),
        "REAC": (ReacParser, RawReac),
        "INDI": (IndiParser, RawIndi),
        "THER": (TherapParser, RawTher),
        "OUTC": (OutcomeParser, RawOutcome),
        "RPSR": (RpsrParser, RawRpsr),
    }

    print("\n[DEBUG] Beginning file → parser matching:")
    print("---------------------------------------------------------")

    # Iterate mapping
    for prefix, (parser_cls, model_cls) in files_mapping.items():

        print(f"\n[DEBUG] Searching for prefix: {prefix}")

        file_path = next(
            (f for f in all_files if f.is_file() and f.name.upper().startswith(prefix)),
            None
        )

        if file_path:
            print(f"[DEBUG] MATCHED: prefix={prefix} → file={file_path.name}")
            print(f"[DEBUG] Using parser={parser_cls.__name__}, model={model_cls.__name__}")

            process_file(
                file_path,
                parser_cls,
                model_cls,
                report_year=year,
                report_quarter=quarter
            )
        else:
            print(f"[DEBUG] No file found for prefix {prefix} → skipping")

    print("\n=========== ETL DEBUG COMPLETE ===========\n")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Load FAERS ZIP into database (debug mode)")
    parser.add_argument("zip_path", type=str, help="Path to FAERS ZIP file")
    args = parser.parse_args()
    run_etl(args.zip_path)
