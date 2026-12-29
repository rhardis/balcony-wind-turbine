from pathlib import Path
from build123d import Cylinder, export_stl

OUT_DIR = Path("cad/exports")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def build_hub(outer_radius_mm: float = 20.0, height_mm: float = 15.0):
    return Cylinder(radius=outer_radius_mm, height=height_mm)


if __name__ == "__main__":
    hub = build_hub()
    out_path = OUT_DIR / "hub_stub.stl"
    export_stl(hub, str(out_path))
    print(f"Exported {out_path}")
