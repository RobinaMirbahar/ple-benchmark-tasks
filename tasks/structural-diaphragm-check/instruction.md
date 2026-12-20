# ASCE 7-22 Roof Diaphragm Shear & Collector Force Verification

Using `starting_files/building_params.json`, evaluate a single-story rectangular steel roof diaphragm spanning $L = 180\text{ ft}$ between two end shear walls of width $B = 90\text{ ft}$ (actual shear wall length along each end is $60\text{ ft}$, requiring a collector drag strut).

## Governing Equations
- Seismic roof weight: $W = L \cdot B \cdot w_{DL}$ (lb)
- Base shear: $V = (S_{DS} / (R / I_e)) \cdot W$ (lb)
- End diaphragm unit shear: $v_u = (V / 2) / B$ (plf)
- Design diaphragm capacity: $\phi v_n = \phi \cdot v_{nom}$ (plf); Utilization ratio $D/C = v_u / (\phi v_n)$
- Collector amplified axial force (ASCE 7 $\Omega_0$): $F_{coll} = \Omega_0 \cdot (V / 2) \cdot (1 - L_{wall} / B)$ (lb)

## Required Deliverable
Write `files/diaphragm_check.json` with keys: `roof_weight_kips`, `base_shear_kips`, `unit_shear_plf`, `design_capacity_plf`, `dc_ratio`, `passes_diaphragm`, `collector_force_kips`.
