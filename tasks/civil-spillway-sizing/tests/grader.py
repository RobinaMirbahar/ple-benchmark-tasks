import json, sys
from pathlib import Path

BASE = Path("/workspace") if Path("/workspace").exists() else Path(__file__).resolve().parent.parent / "environment"
p = json.loads((BASE / "starting_files" / "hydrology_params.json").read_text())
qp = p["runoff_coeff_C"] * p["rainfall_intensity_in_hr"] * p["drainage_area_acres"]
h = (qp / (p["weir_coeff_Cw"] * p["proposed_weir_length_ft"])) ** (2.0 / 3.0)
wse = p["crest_elevation_ft"] + h
fb = p["top_of_embankment_ft"] - wse
h_max = p["top_of_embankment_ft"] - p["min_freeboard_ft"] - p["crest_elevation_ft"]
l_min = qp / (p["weir_coeff_Cw"] * (h_max ** 1.5))
EXP = {"peak_inflow_cfs": qp, "head_ft": h, "peak_wse_ft": wse, "freeboard_ft": fb, "min_required_weir_length_ft": l_min}

out = BASE / "files" / "spillway_audit.json"
if not out.exists():
    print("SCORE: 0.000")
    sys.exit(0)
g = json.loads(out.read_text())
hits = sum(1 for k, v in EXP.items() if abs(g.get(k, -1e9) - v) / max(abs(v), 1e-6) <= 0.01)
if g.get("passes_freeboard") is (fb >= p["min_freeboard_ft"]): hits += 1
print(f"SCORE: {hits/(len(EXP)+1):.3f}")
