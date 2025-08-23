# alan_tarama.py
import matplotlib.pyplot as plt
from area_check import Point, point_in_polygon

def draw_polygon(coords):
    """Draw the polygon edges."""
    for i in range(len(coords) - 1):
        plt.plot([coords[i][0], coords[i + 1][0]],
                 [coords[i][1], coords[i + 1][1]], color='b')

def generate_grid(polygon_points, step_x=50/11100000, step_y=10/11100000):
    """
    Generate grid points inside the polygon.
    step_x and step_y define grid spacing in degrees.
    """
    xs = [p.x for p in polygon_points]
    ys = [p.y for p in polygon_points]

    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    filtered_points = []
    for x in frange(min_x, max_x, step_x):
        for y in frange(min_y, max_y, step_y):
            p = Point(x, y)
            if point_in_polygon(p, polygon_points):
                filtered_points.append(p)
    return filtered_points

def frange(start, stop, step):
    """Range function for floating-point values."""
    while start <= stop:
        yield start
        start += step

if __name__ == "__main__":
    # Polygon coordinates
    coords = [
        (40.8123171663682, 29.3599024415016),
        (40.8122806255994, 29.3598930537701),
        (40.8122735204476, 29.3599560856819),
        (40.8123090461991, 29.359964132309),
        (40.81228481, 29.3599200),
        (40.81228490, 29.3599300),
        (40.8123171663682, 29.3599024415016)  # close the polygon
    ]

    polygon_points = [Point(x, y) for x, y in coords]

    # Draw the polygon
    draw_polygon(coords)

    # Generate grid points inside the polygon
    points = generate_grid(polygon_points)

    # Plot the filtered points
    for p in points:
        plt.plot(p.x, p.y, 'go', markersize=2)

    plt.show()
