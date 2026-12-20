import json, sys
from pathlib import Path

BASE = Path("/workspace") if Path("/workspace").exists() else Path(__file__).resolve().parent.parent / "environment"
p = json.loads((BASE / "starting_files" / "building_params.json").read_text())
W = p["roof_length_L_ft"] * p["roof_width_B_ft"] * p["roof_dead_load_psf"]
V = (p["sds"] / (p["response_mod_R"] / p["importance_factor_Ie"])) * W
vu = (V / 2.0) / p["roof_width_B_ft"]
cap = p["phi_shear"] * p["deck_nominal_shear_plf"]
dc = vu / cap
f_coll = p["overstrength_omega0"] * (V / 2.0) * (1.0 - p["wall_length_end_ft"] / p["roof_width_B_ft"])
EXP = {"roof_weight_kips": W/1000, "base_shear_kips": V/1000, "unit_shear_plf": vu, "design_capacity_plf": cap, "dc_ratio": dc, "collector_force_kips": f_coll/1000}

out = BASE / "files" / "diaphragm_check.json"
if not out.exists():
    print("SCORE: 0.000")
    sys.exit(0)
g = json.loads(out.read_text())
hits = sum(1 for k, v in EXP.items() if abs(g.get(k, -1e9) - v) / max(abs(v), 1e-6) <= 0.01)
if g.get("passes_diaphragm") is (dc <= 1.0): hits += 1
print(f"SCORE: {hits/(len(EXP)+1):.3f}")
