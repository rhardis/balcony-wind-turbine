# Balcony Wind Turbine

Small-scale, 3D-printable balcony wind turbine designed to harvest gusty urban wind and charge a **5V USB power bank / 1S 3.7V Li-ion pack**.

## Goals
- Parametric CAD in Python (`build123d`), inspected and FEM-checked in **FreeCAD** (`CalculiX` + `Gmsh`).
- Fast aerodynamic sizing via Python BEM scripts; 3D CFD in **OpenFOAM** (Docker on Apple Silicon `arm64`) visualized in **ParaView**.
- Rectification, voltage clamping, and charge-control electronics designed in **KiCad** and verified in **ngspice**.
- Print-ready STLs built automatically by **GitHub Actions** and sliced in **OrcaSlicer**.

## Folder Layout
- `cad/src/` — Parametric `build123d` Python scripts
- `cad/exports/` — Generated `.stl` and `.step` files (gitignored; built by CI)
- `fea/` — FreeCAD FEM studies and gust load-case notes
- `cfd/` — BEM scripts and OpenFOAM case dictionaries
- `electrical/` — KiCad schematic/PCB and `ngspice` simulations
- `docs/decisions/` — Short Architecture Decision Records (ADRs)
- `tests/` — Automated geometry and sizing sanity checks
- `.github/workflows/` — GitHub Actions CI workflows

## Quick Commands
```bash
uv run pytest -v
uv run python cad/src/rotor_stub.py
```
