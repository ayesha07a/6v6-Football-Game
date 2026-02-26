# task1
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

WIDTH, HEIGHT = 800, 400
COUNT = 210

rain_x = []
rain_y = []
air = []
rain_len = []
rn_fall = []
sky = 0.0
drift = 0
pressing_key = None
pressing_arr = None
for i in range(COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(HEIGHT, HEIGHT + 150)
    rain_x.append(x)
    rain_y.append(y)
    drift_direction = random.choice([-2, -1, 0, 1, 2])
    air.append(drift_direction)
    length = random.randint(10, 15)
    speed = random.randint(4, 6)
    rain_len.append(length)
    rn_fall.append(speed)

def iterate():
    glViewport(0, 0, WIDTH, HEIGHT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, WIDTH, 0, HEIGHT, 0.0, 1.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

def showScreen():
    global drift, sky, pressing_key, pressing_arr
    if pressing_key == b'l':
        sky = min(1.0, sky + 0.1)
        pressing_key = None
    elif pressing_key == b'd':
        sky = max(0.0, sky - 0.1)
        pressing_key = None

    if pressing_arr == GLUT_KEY_LEFT:
        drift = max(-3, drift - 1) 
        pressing_arr = None
    elif pressing_arr == GLUT_KEY_RIGHT:
        drift = min(3, drift + 1)   
        pressing_arr = None
    glClearColor(0.1 + 0.5 * sky, 0.1 + 0.5 * sky, 0.2 + 0.5 * sky, 1.0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    iterate()


    glColor3f(0.0, 1.0, 0.0)
    glBegin(GL_TRIANGLES)
    for i in range(0, WIDTH, 30):
      glVertex2f(i, 50)
      glVertex2f(i + 15, 100)
      glVertex2f(i + 30, 50)
    glEnd()

    light=0.4 + 0.6 * sky
    glColor3f(1.0 * light, 0.9 * light, 0.7 * light)
    glBegin(GL_TRIANGLES)
    glVertex2f(300, 50)
    glVertex2f(300, 200)
    glVertex2f(500, 200)
    glVertex2f(300, 50)
    glVertex2f(500, 200)
    glVertex2f(500, 50)
    glEnd()

    glColor3f(0.5 * light, 0.1 * light, 0.1 * light)
    glBegin(GL_TRIANGLES)
    glVertex2f(280, 200)
    glVertex2f(400, 300)
    glVertex2f(520, 200)
    glEnd()

    glColor3f(0.4 * light, 0.2 * light, 0.1 * light)
    glBegin(GL_TRIANGLES)
    glVertex2f(370, 50)
    glVertex2f(370, 120)
    glVertex2f(430, 120)
    glVertex2f(370, 50)
    glVertex2f(430, 120)
    glVertex2f(430, 50)
    glEnd()


    glColor3f(0.4, 0.2, 0.1)   
    glBegin(GL_TRIANGLES)
    glVertex2f(320, 130)
    glVertex2f(320, 160)
    glVertex2f(350, 160)
    glVertex2f(320, 130)
    glVertex2f(350, 160)
    glVertex2f(350, 130)
    glVertex2f(450, 130)
    glVertex2f(450, 160)
    glVertex2f(480, 160)
    glVertex2f(450, 130)
    glVertex2f(480, 160)
    glVertex2f(480, 130)
    glEnd()

    if sky>0.5:
        glColor3f(0.2, 0.2, 0.8)
    else:
        glColor3f(0.7, 0.7, 1.0)

    glBegin(GL_LINES)
    for i in range(COUNT):
        if air[i] < drift:
            air[i] += 0.2
        elif air[i] > drift:
            air[i] -= 0.2

        rain_x[i] += air[i]
        rain_y[i] -= rn_fall[i]

        glVertex2f(rain_x[i], rain_y[i])
        glVertex2f(rain_x[i] + air[i] * 0.5, rain_y[i] - rain_len[i])

        if rain_y[i] < 0 or rain_x[i] < 0 or rain_x[i] > WIDTH:
          rain_y[i] = HEIGHT + random.randint(10, 100)
          rain_x[i] = random.randint(0, WIDTH)
          air[i] = drift + random.choice([-1, 0, 1])  
    glEnd()

    glutSwapBuffers()
    glutPostRedisplay()

def for_key(key, x, y):
    global pressing_key
    pressing_key = key

def for_arrow(key, x, y):
    global pressing_arr
    pressing_arr = key


glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(WIDTH, HEIGHT)
glutCreateWindow(b"")
glutDisplayFunc(showScreen)
glutIdleFunc(showScreen)
glutKeyboardFunc(for_key)
glutSpecialFunc(for_arrow)
glMatrixMode(GL_PROJECTION)
glLoadIdentity()
gluPerspective(60, WIDTH / HEIGHT, 1, 1000)
glMatrixMode(GL_MODELVIEW)
glLoadIdentity()
glutMainLoop()



# ////////////////////////////////////////////////////////////////////////////////////////////////////////
# task2
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

width, height = 800, 600
dots = []
blink = False
freeze = False
og_speed = 0.5
speed = og_speed
frz_speed = None
blink_count = 0

count = 48

directions = [(-1, 1), (-1, -1), (1, 1), (1, -1)]
colors = [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (1.0, 0.0, 1.0), (0.0, 1.0, 1.0), (0.0, 0.0, 1.0), (1.0, 1.0, 0.0) ] 


def convert_coordinate(x,y):
    global width, height
    a = x - (width/2)
    b = (height/2) - y 
    return a,b

def for_box():
    glColor3f(1.0, 1.0, 1.0)
    glBegin(GL_LINES)
    glVertex2f(-200, 200)
    glVertex2f(200, 200)
    glVertex2f(-200, -200)
    glVertex2f(200, -200)
    glVertex2f(-200, 200)
    glVertex2f(-200, -200)
    glVertex2f(200, 200)
    glVertex2f(200, -200)
    glEnd()

def draw_points():
    glPointSize(8)
    glBegin(GL_POINTS)
    for dot in dots:
      if dot["visible"]:
        glColor3f(dot["r"], dot["g"], dot["b"])
        glVertex2f(dot["x"], dot["y"])
    glEnd()

def mouseListener(button, state, x, y):
    global blink, blink_count
    if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        c_x, c_y = convert_coordinate(x, y)
        if -200 < c_x < 200 and -200 < c_y < 200:
          if len(dots) < count:
            index = len(dots)
            dx, dy = directions[index % len(directions)]
            r, g, b = colors[index % len(colors)]
            dots.append({ "x": c_x,"y": c_y,"dx": dx,"dy": dy,"r": r,"g": g,"b": b,"visible": True})

    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        blink = not blink
        blink_count = 0
        if not blink:
          for dot in dots:
              dot["visible"] = True

    glutPostRedisplay()

def specialKeyListener(key, x, y):
    global speed, og_speed
    if key == GLUT_KEY_UP:
      speed *= 1.5
      og_speed = speed
    if key == GLUT_KEY_DOWN:
      speed /= 1.5
      og_speed = speed
    glutPostRedisplay()

def keyboardListener(key, x, y):
    global freeze, speed, frz_speed
    if key == b' ':
        freeze = not freeze
        if freeze:
            frz_speed = speed
            speed = 0
        else:
            if frz_speed is not None:
                speed = frz_speed
            else:
                speed= og_speed
                for dot in dots:
                    dot["visible"] = True
    glutPostRedisplay()

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glClearColor(0, 0, 0, 0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(0, 0, 200, 0, 0, 0, 0, 1, 0)
    glMatrixMode(GL_MODELVIEW)

    for_box()
    draw_points()

    glutSwapBuffers()

def animate():
    global blink_count
    if not freeze:
        for dot in dots:
          dot["x"] += dot["dx"] * speed
          dot["y"] += dot["dy"] * speed
          if dot["x"] >= 200 or dot["x"] <= -200:
              dot["dx"] *= -1
          if dot["y"] >= 200 or dot["y"] <= -200:
              dot["dy"] *= -1

    if blink and not freeze:
        blink_count += 1
        if blink_count > 30:
            for dot in dots:
                dot["visible"] = not dot["visible"]
            blink_count = 0
    glutPostRedisplay()

def init():
    glClearColor(0, 0, 0, 0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(104, 1, 1, 1000.0)


glutInit()
glutInitWindowSize(width, height)
glutInitWindowPosition(0, 0)
glutInitDisplayMode(GLUT_DEPTH | GLUT_DOUBLE | GLUT_RGB)
glutCreateWindow(b"")
init()
glutDisplayFunc(display)
glutIdleFunc(animate)
glutKeyboardFunc(keyboardListener)
glutSpecialFunc(specialKeyListener)
glutMouseFunc(mouseListener)

glutMainLoop()