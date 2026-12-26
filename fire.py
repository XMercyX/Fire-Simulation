import pygame as pg
from pygame import quit

import random

COLORMAP = {
    0:  (0, 0, 0),         # black
    1:  (64, 0, 0),
    2:  (128, 0, 0),
    3:  (191, 0, 0),
    4:  (255, 0, 0),       # red
    5:  (255, 32, 0),
    6:  (255, 64, 0),
    7:  (255, 96, 0),
    8:  (255, 128, 0),     # orange
    9:  (255, 159, 0),
    10: (255, 191, 0),
    11: (255, 223, 0),
    12: (255, 255, 0),    # yellow
    13: (255, 255, 64),
    14: (255, 255, 128),
    15: (255, 255, 191),
    16: (255, 255, 255),  # white
}

CU_COLORMAP = {
    0:  (0, 0, 0),         # black
    1:  (0, 0, 0),
    2:  (0, 0, 0),
    3:  (0, 0, 0),
    4:  (0, 0, 0),       # red
    5:  (0, 32, 0),
    6:  (0, 64, 0),
    7:  (0, 96, 0),
    8:  (0, 128, 0),     # orange
    9:  (0, 159, 0),
    10: (0, 191, 0),
    11: (0, 223, 0),
    12: (0, 255, 0),    # yellow
    13: (0, 255, 64),
    14: (0, 255, 128),
    15: (0, 255, 191),
    16: (0, 255, 255),  # white
}

PINK_COLORMAP = {
    0:  (0,   0, 0),         # black
    1:  (64,  0, 0),
    2:  (128, 0, 0),
    3:  (191, 0, 0),
    4:  (255, 0, 0),       # red
    5:  (255, 0, 0),
    6:  (255, 0, 0),
    7:  (255, 0, 0),
    8:  (255, 0, 0),     # orange
    9:  (255, 0, 0),
    10: (255, 0, 0),
    11: (255, 0, 0),
    12: (255, 0, 0),    # yellow
    13: (255, 0, 64),
    14: (255, 0, 128),
    15: (255, 0, 191),
    16: (255, 0, 255),  # white
}

T_COLORMAP = {
    0:  (0,   0,   0, ),         # black
    1:  (64,  0,   64,),
    2:  (128, 0,   128),
    3:  (191, 0,   191),
    4:  (255, 0,   255),       # red
    5:  (255, 32,  255),
    6:  (255, 64,  255),
    7:  (255, 96,  255),
    8:  (255, 128, 255),     # orange
    9:  (255, 159, 255),
    10: (255, 191, 255),
    11: (255, 223, 255),
    12: (255, 255, 255),    # yellow
    13: (255, 255, 255),
    14: (255, 255, 255),
    15: (255, 255, 255),
    16: (255, 255, 255),  # white
}

SCREEN_SIZE = SCREEN_WIDTH, SCREEN_HEIGHT = 75, 100

pg.init()
flags =  pg.SCALED
screen = pg.display.set_mode(SCREEN_SIZE, flags, vsync = 0)
clock = pg.time.Clock()

running = True

MAX_FUEL = 16

FLAME_SCALE = 2

SCENE = []

storePixelColor = pg.Color(0,0,0)

for y in range(SCREEN_HEIGHT):

    temp = []
    
    for x in range(SCREEN_WIDTH):
        if y == SCREEN_HEIGHT - 1:
            temp.append(MAX_FUEL)
        else:
            temp.append(0)

    SCENE.append(temp)

def updateScene():
    global SCENE
    NEW_SCENE = SCENE

    for row_index in range(len(NEW_SCENE) - 1):
        for column_index in range(len(NEW_SCENE[row_index])):
            R = SCENE[row_index + 1][column_index]
            NEW_SCENE[row_index][column_index] = R - random.randint(0,2)//FLAME_SCALE
            if NEW_SCENE[row_index][column_index] < 0:
                NEW_SCENE[row_index][column_index] = 0
    SCENE = NEW_SCENE

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_q:
                running = False

    screen.fill("purple")

    for y in range(len(SCENE)):
        for x in range(len(SCENE[y])):
            screen.set_at((x,y), pg.Color(COLORMAP[SCENE[y][x]]))

    updateScene()

    pg.display.flip()

    clock.tick(60)

quit()