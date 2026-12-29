# ADR 001: VAWT vs. Shrouded HAWT for Balcony Wind

- **Status:** Draft (`BWT-1`)
- **Target:** Charge a 5V USB power bank / 1S 3.7V Li-ion pack from a balcony rail mount

## Options to Compare
1. **Vertical-Axis Wind Turbine (VAWT — e.g., Savonius / helical Savonius):**
   - Pros: Omnidirectional (no yaw mechanism), handles gusty/turbulent balcony wind well, simple print.
   - Cons: Lower peak aerodynamic efficiency than HAWT.
2. **Small Shrouded Horizontal-Axis Wind Turbine (HAWT):**
   - Pros: Higher efficiency in steady, aligned wind.
   - Cons: Needs tail vane / yaw bearing, sensitive to swirling flow near building walls.

## Decision Criteria
- Balcony wind direction variability & railing clearance
- Max safe rotor diameter & noise level
- Ease of 3D printing without excessive supports (PETG/ASA)
- Cut-in wind speed vs. available low-RPM PM generator

## Decision
TBD after measuring balcony railing envelope (`BWT-2`).
