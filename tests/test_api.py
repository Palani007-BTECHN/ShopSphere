"""API checks. Run after the pipeline: python tests/test_api.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "web"))
from app import app  # noqa: E402

client = app.test_client()
all_data = client.get("/api/dashboard").get_json()
mobile = client.get("/api/dashboard?source_system=Mobile+App").get_json()
assert client.get("/").status_code == 200
assert 0 < mobile["kpis"]["Total orders"] < all_data["kpis"]["Total orders"]
assert client.get("/api/dashboard?from=abc").status_code == 400
assert client.get("/api/dashboard?city=Nowhere").get_json()["kpis"]["Total orders"] == 0
print("API tests passed. Source:", all_data["origin"], all_data["kpis"])
