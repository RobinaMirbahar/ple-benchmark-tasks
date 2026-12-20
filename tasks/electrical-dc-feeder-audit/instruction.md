# Data-Center 480V Feeder Sizing & NEC 2023 Derating Audit

You are the Electrical Engineer of Record reviewing three 480V 3-phase data-hall feeders in `starting_files/feeder_schedule.csv` along with the binding field update in `starting_files/rfi_004_correction.txt`.

## Required Deliverable
Write `files/feeder_audit.json` containing a JSON object with key `"feeders"` mapping each `feeder_id` (`"F-101"`, `"F-102"`, `"F-103"`) to:
- `"load_current_a"`: full-load 3-phase current $I = S / (\sqrt{3} V_{LL})$ (A, rounded to 2 decimals)
- `"required_ampacity_a"`: minimum required pre-derated ampacity $1.25 \cdot I / (k_{amb} \cdot k_{bundle})$ (A, rounded to 2 decimals)
- `"sets_parallel"`: minimum integer number of parallel sets (1..4) using the smallest total copper kcmil that satisfies both ampacity and <= 3.0% voltage drop
- `"conductor_kcmil"`: selected conductor size (250, 350, 500, or 600)
- `"voltage_drop_pct"`: resulting 3-phase voltage drop percentage (rounded to 3 decimals)
