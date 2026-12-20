import json, sys
from pathlib import Path

BASE = Path("/workspace") if Path("/workspace").exists() else Path(__file__).resolve().parent.parent / "environment"
s = json.loads((BASE / "starting_files" / "chw_plant_spec.json").read_text())
gpm = 24.0 * s["design_cooling_tons"] / s["delta_t_f"]
tdh = s["safety_factor_head"] * (s["pipe_friction_ft_per_100ft"] * s["equivalent_pipe_length_ft"] / 100.0 + s["chiller_evap_drop_ft"] + s["ahu_coil_and_valve_drop_ft"])
kw = 0.7457 * (gpm * tdh) / (3960.0 * s["pump_efficiency"] * s["motor_efficiency"])
akwh = kw * s["operating_hours_per_year"] * s["avg_part_load_power_fraction"]
acost = akwh * s["electricity_rate_usd_per_kwh"]
pv = acost * (1.0 - (1.0 + s["discount_rate"]) ** (-s["analysis_years"])) / s["discount_rate"]
EXP = {"flow_gpm": gpm, "tdh_ft": tdh, "design_kw": kw, "annual_energy_kwh": akwh, "annual_cost_usd": acost, "pv_15yr_energy_usd": pv}

p = BASE / "files" / "chw_pump_audit.json"
if not p.exists():
    print("SCORE: 0.000")
    sys.exit(0)
g = json.loads(p.read_text())
hits = sum(1 for k, v in EXP.items() if abs(g.get(k, -1e9) - v) / max(abs(v), 1e-6) <= 0.01)
print(f"SCORE: {hits/len(EXP):.3f}")
