import pygame, sys, math

# ——— Init Pygame ——————————————————————————————————
pygame.init()
W, H = 800, 600
screen = pygame.display.set_mode((W,H))
clock = pygame.time.Clock()

# ——— Colors & Bodies —————————————————————————
BLACK = (0,0,0)
SUN_COLOR   = (255,204,0)
EARTH_COLOR = (33,150,243)
MOON_COLOR  = (238,238,238)

sun = {"x":W//2, "y":H//2, "r":40}
earth = {
    "r":15, "orbit_r":150, "angle":0,
    "speed": 0.01
}
moon = {
    "r":6, "orbit_r":50, "angle":0,
    "speed":0.04,
    "removing": False,
    "vx":0, "vy":0
}

# ——— Main Loop —————————————————————————————————
running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        if e.type == pygame.KEYDOWN:
            # press SPACE to remove moon
            if e.key == pygame.K_SPACE:
                moon["removing"] = True

    screen.fill(BLACK)

    # Draw Sun
    pygame.draw.circle(screen, SUN_COLOR,
                       (sun["x"], sun["y"]), sun["r"])

    # Update Earth
    earth["angle"] += earth["speed"]
    ex = sun["x"] + math.cos(earth["angle"])*earth["orbit_r"]
    ey = sun["y"] + math.sin(earth["angle"])*earth["orbit_r"]
    pygame.draw.circle(screen, EARTH_COLOR, (int(ex),int(ey)), earth["r"])
    pygame.draw.circle(screen, (200,200,200,50),
                       (sun["x"],sun["y"]), earth["orbit_r"],1)

    # Update Moon
    if not moon["removing"]:
        moon["angle"] += moon["speed"]
        # instantaneous velocity vector
        moon["vx"] = math.cos(moon["angle"]) * moon["speed"] * 300
        moon["vy"] = math.sin(moon["angle"]) * moon["speed"] * 300

    if "mx" not in moon:
        # initial position
        moon["mx"] = ex + math.cos(moon["angle"])*moon["orbit_r"]
        moon["my"] = ey + math.sin(moon["angle"])*moon["orbit_r"]
    else:
        # drift if removing
        moon["mx"] += moon["vx"] * (1 if moon["removing"] else 0)
        moon["my"] += moon["vy"] * (1 if moon["removing"] else 0)
        # if it's far off, stop updating
        if moon["removing"] and (moon["mx"]<0 or moon["mx"]>W or moon["my"]<0 or moon["my"]>H):
            # clear the moon by skipping draw
            moon["r"] = 0

    # Draw Moon
    if moon["r"]>0:
        pygame.draw.circle(screen, MOON_COLOR,
                           (int(moon["mx"]), int(moon["my"])), moon["r"])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()