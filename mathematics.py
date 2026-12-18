import math

def rotate_y(vertex, angle):

    x, y, z = vertex

    cos_angle = math.cos(angle)
    sin_angle = math.sin(angle)

    new_x = x * cos_angle + z * sin_angle
    new_y = y
    new_z = -x * sin_angle + z * cos_angle

    return(new_x, new_y, new_z)