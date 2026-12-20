# Chilled-Water Plant Pump Head & 15-Year Life-Cycle Energy Audit

Using `starting_files/chw_plant_spec.json`, size the primary chilled-water pump flow rate, total dynamic head (TDH), design electrical input power, annual energy cost, and 15-year present value (PV) of pumping energy.

## Governing Equations
- Design flow: $\text{GPM} = 24 \cdot \text{Tons} / \Delta T$
- Total Dynamic Head: $\text{TDH} = \text{SF} \cdot (h_{pipe} + h_{evap} + h_{coil})$
- Design electrical power: $P_{kW} = 0.7457 \cdot (\text{GPM} \cdot \text{TDH}) / (3960 \cdot \eta_{pump} \cdot \eta_{motor})$
- Annual energy: $E_{kWh} = P_{kW} \cdot \text{hours} \cdot f_{part\_load}$
- Present Value factor: $\text{PVF} = (1 - (1 + r)^{-N}) / r$

## Required Deliverable
Write `files/chw_pump_audit.json` with keys: `flow_gpm`, `tdh_ft`, `design_kw`, `annual_energy_kwh`, `annual_cost_usd`, `pv_15yr_energy_usd`.
