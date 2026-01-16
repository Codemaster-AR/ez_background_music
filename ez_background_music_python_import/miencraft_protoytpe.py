import pygame
import math

pygame.init()
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Camera
cam_x, cam_y, cam_z = 0, 1.5, -6
rot_y = 0

FOV = 400

# Colors
GRASS = (100, 200, 100)
DIRT = (120, 90, 50)
STONE = (140, 140, 140)

# Cube vertices
cube_vertices = [
    (-0.5, -0.5, -0.5),
    ( 0.5, -0.5, -0.5),
    ( 0.5,  0.5, -0.5),
    (-0.5,  0.5, -0.5),
    (-0.5, -0.5,  0.5),
    ( 0.5, -0.5,  0.5),
    ( 0.5,  0.5,  0.5),
    (-0.5,  0.5,  0.5),
]

faces = [
    (0,1,2,3),
    (4,5,6,7),
    (0,1,5,4),
    (2,3,7,6),
    (1,2,6,5),
    (0,3,7,4),
]

def project(x, y, z):
    z += 0.0001
    scale = FOV / z
    return int(x * scale + WIDTH / 2), int(-y * scale + HEIGHT / 2)

def draw_cube(x, y, z, color):
    transformed = []
    for vx, vy, vz in cube_vertices:
        px = vx + x - cam_x
        py = vy + y - cam_y
        pz = vz + z - cam_z

        # Rotate around Y axis
        dx = px * math.cos(rot_y) - pz * math.sin(rot_y)
        dz = px * math.sin(rot_y) + pz * math.cos(rot_y)

        transformed.append((dx, py, dz))

    face_depth = []
    for face in faces:
        avg_z = sum(transformed[i][2] for i in face) / 4
        face_depth.append((avg_z, face))

    face_depth.sort(reverse=True)

    for _, face in face_depth:
        points = []
        for i in face:
            px, py, pz = transformed[i]
            if pz <= 0:
                return
            points.append(project(px, py, pz))
        pygame.draw.polygon(screen, color, points)

# Flat world
world = []
for x in range(-5, 6):
    for z in range(-5, 6):
        world.append((x, 0, z, GRASS))
        world.append((x, -1, z, DIRT))
        world.append((x, -2, z, STONE))

running = True
while running:
    screen.fill((135, 206, 235))
    clock.tick(60)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]: rot_y -= 0.05
    if keys[pygame.K_d]: rot_y += 0.05
    if keys[pygame.K_w]:
        cam_x += math.sin(rot_y) * 0.1
        cam_z += math.cos(rot_y) * 0.1
    if keys[pygame.K_s]:
        cam_x -= math.sin(rot_y) * 0.1
        cam_z -= math.cos(rot_y) * 0.1

    for block in sorted(world, key=lambda b: b[2], reverse=True):
        draw_cube(*block)

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
