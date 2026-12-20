import json, sys
from pathlib import Path

BASE = Path("/workspace") if Path("/workspace").exists() else Path(__file__).resolve().parent.parent / "environment"
EXPECTED = {
    "F-101": {"load_current_a": 541.27, "required_ampacity_a": 961.06, "sets_parallel": 3, "conductor_kcmil": 350, "voltage_drop_pct": 0.692},
    "F-102": {"load_current_a": 745.75, "required_ampacity_a": 1136.81, "sets_parallel": 3, "conductor_kcmil": 500, "voltage_drop_pct": 1.018},
    "F-103": {"load_current_a": 372.87, "required_ampacity_a": 708.35, "sets_parallel": 2, "conductor_kcmil": 500, "voltage_drop_pct": 0.382},
}
# Recompute dynamically to avoid typos
import csv, math
AMBIENT = {35: 0.94, 40: 0.88, 45: 0.82}
SIZES = [(250, 255, 0.052), (350, 310, 0.038), (500, 380, 0.027), (600, 420, 0.023)]
EXP = {}
with (BASE / "starting_files" / "feeder_schedule.csv").open() as f:
    for row in csv.DictReader(f):
        fid = row["feeder_id"]
        v = float(row["voltage_ll_v"])
        length = 420.0 if fid == "F-102" else float(row["length_ft"])
        i_fl = float(row["load_kva"]) * 1000.0 / (math.sqrt(3) * v)
        k_bun = 1.0 if int(row["conductors_in_raceway"]) <= 3 else (0.8 if int(row["conductors_in_raceway"]) <= 6 else 0.7)
        req = 1.25 * i_fl / (AMBIENT[int(row["ambient_c"])] * k_bun)
        best = min(
            ((s * k, s, k, 100.0 * math.sqrt(3) * i_fl * length * (r / s) / 1000.0 / v)
             for s in range(1, 5) for k, a, r in SIZES
             if s * a >= req and 100.0 * math.sqrt(3) * i_fl * length * (r / s) / 1000.0 / v <= 3.0)
        )
        EXP[fid] = (i_fl, req, best[1], best[2], best[3])

p = BASE / "files" / "feeder_audit.json"
if not p.exists():
    print("SCORE: 0.000 (missing files/feeder_audit.json)")
    sys.exit(0)
data = json.loads(p.read_text()).get("feeders", {})
hits, total = 0, 15
for fid, (i_fl, req, s, k, vd) in EXP.items():
    g = data.get(fid, {})
    if abs(g.get("load_current_a", -1) - i_fl) <= 0.5: hits += 1
    if abs(g.get("required_ampacity_a", -1) - req) <= 2.0: hits += 1
    if g.get("sets_parallel") == s: hits += 1
    if g.get("conductor_kcmil") == k: hits += 1
    if abs(g.get("voltage_drop_pct", -1) - vd) <= 0.05: hits += 1
print(f"SCORE: {hits/total:.3f}")
