"""Run all stages. Use --no-db to skip MySQL, --new-data to regenerate sample data."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).parent
steps = ["m1_profile_data", "m1_integrate", "m2_clean_transform", "m3_load_mysql",
         "m4_reconcile", "m4_business_report", "m4_build_dashboard"]
if "--new-data" in sys.argv or not (root / "data" / "raw" / "products.csv").exists():
    steps.insert(0, "m1_generate_sample_data")
if "--no-db" in sys.argv:
    steps = [s for s in steps if s not in ("m3_load_mysql", "m4_business_report")]
for step in steps:
    print(f"== {step}")
    subprocess.run([sys.executable, str(root / "src" / f"{step}.py")], check=True)
