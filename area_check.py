# area_check.py

class Point:
    """Class to represent a 2D coordinate point."""
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y


def point_in_polygon(point: Point, polygon: list[Point]) -> bool:
    """
    Check if a given point lies inside a polygon.
    Uses the ray-casting algorithm.
    """
    num_vertices = len(polygon)
    x, y = point.x, point.y
    inside = False

    p1 = polygon[0]
    for i in range(1, num_vertices + 1):
        p2 = polygon[i % num_vertices]

        if y > min(p1.y, p2.y):
            if y <= max(p1.y, p2.y):
                if x <= max(p1.x, p2.x):
                    if p1.y != p2.y:  # prevent division by zero
                        x_intersection = (y - p1.y) * (p2.x - p1.x) / (p2.y - p1.y) + p1.x
                    else:
                        x_intersection = p1.x

                    if p1.x == p2.x or x <= x_intersection:
                        inside = not inside
        p1 = p2

    return inside
