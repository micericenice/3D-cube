from .cube import VERTICES, EDGES
from .mathematics import rotate_x, rotate_y, rotate_z
from .projection import project
from .renderer import (
    create_screen,
    draw_line,
    display_screen,
    draw_status,
    get_depth_character
)

from . import config
from .terminal import clear_screen, read_key
import time

def main():
    rotation_speed_x = config.ROTATION_SPEED_X
    rotation_speed_y = config.ROTATION_SPEED_Y
    rotation_speed_z = config.ROTATION_SPEED_Z

    focal_length = config.FOCAL_LENGTH
    camera_distance = config.CAMERA_DISTANCE

    angle_x = 0
    angle_y = 0
    angle_z = 0

    paused = False

    previous_frame = time.perf_counter()
    current_fps = 0


    while True:
        frame_start = time.perf_counter()

        delta_time = frame_start - previous_frame
        previous_frame = frame_start

        # keyboard controls
        key = read_key()

        if key is not None:

            if key == "q":
                break

            elif key == " ":
                paused = not paused

            # camera controls
            elif key == "+" or key == "=":
                focal_length += 5
            elif key == '-':
                focal_length = max(5, focal_length - 5)
            elif key == "]":
                camera_distance += 0.5
            elif key == "[":
                camera_distance = max(1, camera_distance - 0.5)

            # increase individual axis speeds
            elif key == "1":
                direction = -1 if rotation_speed_x < 0 else 1

                rotation_speed_x = direction * min(
                    config.MAX_ROTATION_SPEED,
                    abs(rotation_speed_x) + config.ROTATION_SPEED_STEP
                )

            elif key == "2":
                direction = -1 if rotation_speed_y < 0 else 1

                rotation_speed_y = direction * min(
                    config.MAX_ROTATION_SPEED,
                    abs(rotation_speed_y) + config.ROTATION_SPEED_STEP
                )

            elif key == "3":
                direction = -1 if rotation_speed_z < 0 else 1

                rotation_speed_z = direction * min(
                    config.MAX_ROTATION_SPEED,
                    abs(rotation_speed_z) + config.ROTATION_SPEED_STEP
                )

            # decrease individual axis speeds
            elif key == "4":
                direction = -1 if rotation_speed_x < 0 else 1

                rotation_speed_x = direction * max(
                    config.MIN_ROTATION_SPEED,
                    abs(rotation_speed_x) - config.ROTATION_SPEED_STEP
                )

            elif key == "5":
                direction = -1 if rotation_speed_y < 0 else 1

                rotation_speed_y = direction * max(
                    config.MIN_ROTATION_SPEED,
                    abs(rotation_speed_y) - config.ROTATION_SPEED_STEP
                )

            elif key == "6":
                direction = -1 if rotation_speed_z < 0 else 1

                rotation_speed_z = direction * max(
                    config.MIN_ROTATION_SPEED,
                    abs(rotation_speed_z) - config.ROTATION_SPEED_STEP
                )

            # reverse rotation direction
            elif key == "x":
                rotation_speed_x *= -1

            elif key == "y":
                rotation_speed_y *= -1

            elif key == "z":
                rotation_speed_z *= -1

            # reset cube
            elif key == "r":
                angle_x = 0
                angle_y = 0
                angle_z = 0

                rotation_speed_x = config.ROTATION_SPEED_X
                rotation_speed_y = config.ROTATION_SPEED_Y
                rotation_speed_z = config.ROTATION_SPEED_Z

            # reset camera
            elif key == "c":
                focal_length = config.FOCAL_LENGTH
                camera_distance = config.CAMERA_DISTANCE

        if not paused:
            angle_x += rotation_speed_x * delta_time
            angle_y += rotation_speed_y * delta_time
            angle_z += rotation_speed_z * delta_time

        rotated_vertices = []

        for vertex in VERTICES:
            rotated_x = rotate_x(vertex, angle_x)
            rotated_y = rotate_y(rotated_x, angle_y)
            rotated_z = rotate_z(rotated_y, angle_z)

            rotated_vertices.append(rotated_z)

        projected_vertices = []

        for vertex in rotated_vertices:
            projected = project(vertex, focal_length, camera_distance)
            projected_vertices.append(projected)

        screen = create_screen(
            config.SCREEN_WIDTH,
            config.SCREEN_HEIGHT
        )

        screen_vertices = []

        for vertex in projected_vertices:
            if vertex is None:
                screen_vertices.append(None)
                continue

            x, y, depth = vertex

            screen_x = round(x * 2 + config.SCREEN_WIDTH / 2)
            screen_y = round(
                y + (config.SCREEN_HEIGHT - config.HUD_HEIGHT) / 2
            ) + config.HUD_HEIGHT

            screen_vertices.append((screen_x, screen_y, depth))

        for edge in EDGES:
            start, end = edge

            vertex1 = screen_vertices[start]
            vertex2 = screen_vertices[end]

            if vertex1 is None or vertex2 is None:
                continue

            x1, y1, depth1 = vertex1
            x2, y2, depth2 = vertex2

            average_depth = (depth1 + depth2) / 2

            character = get_depth_character(average_depth)

            draw_line(screen, x1, y1, x2, y2, character)

        draw_status(
            screen,
            paused,
            rotation_speed_x,
            rotation_speed_y,
            rotation_speed_z,
            current_fps,
            focal_length,
            camera_distance,
            config.FOCAL_LENGTH
        )

        clear_screen()
        display_screen(screen)

        elapsed = time.perf_counter() - frame_start

        sleep_time = config.FRAME_TIME - elapsed

        if sleep_time > 0:
            time.sleep(sleep_time)

        total_frame_time = time.perf_counter() - frame_start

        current_fps = 1 / total_frame_time if total_frame_time > 0 else 0