def create_screen(width, height):

    return [[" "] * width for _ in range(height)]

def draw_point(screen, x, y, character="*"):

    height = len(screen)
    width = len(screen[0])

    if 0 <= x < width and 0 <= y < height:
        screen[y][x] = character

def display_screen(screen):

    for row in screen:
        print("".join(row))

def draw_status(screen, paused, speed_x, speed_y, speed_z,
    fps, focal_length, camera_distance, default_focal_length):
    status = "PAUSED" if paused else "RUNNING"

    zoom_percentage = (focal_length / default_focal_length) * 100

    lines = [
        "3D CUBE",
        f"STATUS: {status}",
        f"X: {abs(speed_x):.2f} {'CCW' if speed_x < 0 else 'CW'}",
        f"Y: {abs(speed_y):.2f} {'CCW' if speed_y < 0 else 'CW'}",
        f"Z: {abs(speed_z):.2f} {'CCW' if speed_z < 0 else 'CW'}",
        f"FPS: {fps:.1f}",
        f"Zoom: {zoom_percentage:.0f}%",
        f"Focal Length: {focal_length:.1f}",
        f"Camera Distance: {camera_distance:.1f}",
        "Rotation: 1-6 Speed | X/Y/Z Reverse",
        "Camera: +/- Zoom | [ ] Distance",
        "R Reset Rotation | C Reset Camera | SPACE Pause | Q Quit"
    ]

    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            draw_point(screen, x, y, char)

def draw_line(screen, x1, y1, x2, y2, character="#"):

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    error = dx - dy

    while True:

        draw_point(screen, x1, y1, character)

        if x1 == x2 and y1 == y2:
            break

        double_error = error * 2

        if double_error > -dy:
            error -= dy
            x1 += sx

        if double_error < dx:
            error += dx
            y1 += sy

def get_depth_character(depth):
    if depth < 4:
        return "@"
    elif depth < 5:
        return "#"
    elif depth < 6:
        return "+"
    else:
        return "."