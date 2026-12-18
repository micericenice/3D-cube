def project(vertex, focal_length=40, camera_distance=5):

    x, y, z = vertex

    depth = z + camera_distance

    if depth <= 0:
        return None

    screen_x = (x*focal_length)/depth
    screen_y = (y*focal_length)/depth

    return screen_x, screen_y, depth