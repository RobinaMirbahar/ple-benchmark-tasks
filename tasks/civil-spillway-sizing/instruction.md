# Detention Basin Emergency Spillway Freeboard & Weir Sizing Check

Using `starting_files/hydrology_params.json`, verify whether the proposed 22 ft broad-crested emergency spillway passes the 100-year peak inflow with at least `1.0 ft` of freeboard below the top of embankment (`415.0 ft`).

## Governing Equations
- Rational Method peak inflow: $Q_p = C \cdot i \cdot A$ (cfs)
- Broad-crested weir equation: $Q = C_w \cdot L \cdot H^{3/2} \implies H = (Q_p / (C_w \cdot L))^{2/3}$
- Peak water surface elevation: $\text{WSE} = \text{Crest} + H$
- Freeboard: $\text{FB} = \text{Top\_of\_Embankment} - \text{WSE}$
- Minimum required weir length for `min_freeboard_ft`: $L_{min} = Q_p / (C_w \cdot H_{max}^{3/2})$

## Required Deliverable
Write `files/spillway_audit.json` with keys: `peak_inflow_cfs`, `head_ft`, `peak_wse_ft`, `freeboard_ft`, `passes_freeboard`, `min_required_weir_length_ft`.
