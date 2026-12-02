# Polygon Grid Scanner

Generates a grid of points **inside an arbitrary polygon** defined by GPS coordinates. You can use it to plan area-coverage (survey or "lawnmower") paths for drones, or to split a field into sample points.

## How it works

1. Takes the polygon's bounding box and lays a regular grid over it.
2. Keeps only the grid points that fall inside the polygon, using a **ray-casting point-in-polygon** test.
3. Plots the polygon outline and the points that were kept.

The grid spacing is set in degrees through `step_x` / `step_y`. The defaults are roughly 5 m × 1 m, using ~111 km per degree.

## Requirements

```bash
pip install matplotlib
```

## Usage

Run the demo with the sample polygon:

```bash
python area-scanning.py
```

Or use it as a module:

```python
from area_check import Point
import importlib
scanner = importlib.import_module("area-scanning")

polygon = [Point(40.81231, 29.35990), Point(40.81228, 29.35989),
           Point(40.81227, 29.35995), Point(40.81231, 29.35996),
           Point(40.81231, 29.35990)]          # closed polygon
points = scanner.generate_grid(polygon)
print(len(points), "points inside")
```

## Files

| File | Contents |
|---|---|
| `area_check.py` | `Point` class and the ray-casting `point_in_polygon()` function |
| `area-scanning.py` | Grid generation, polygon drawing and a runnable demo |

## Related

- [DronePathPlanner](https://github.com/mehmethirkali/DronePathPlanner): curved turn paths between waypoints
