# nemin
from OpenGL.GL import*
from OpenGL.GLUT import*
from OpenGL.GLU import*
import random,time

screen_width=800
scrn_hei=600
catcher_x_pos=350
catcher_width=110
catcher_height=20

diamond_x_pos=random.randint(100,700)
diamond_y_pos=580
r=random.uniform(0.5,1.0)
g=random.uniform(0.5,1.0)
b=random.uniform(0.5,1.0)
diamond_rgb=[r,g,b]
is_game_over=False
skip_DD = False

pause=False
score=0
fall_spd=2.0
last_frame_time=time.time()

button_loc={"restart":(50,550,30),"pauseplay":(400,550,30),"quitting":(750,550,30)}

def zonefind(x1,y1,x2,y2):
    dx=x2-x1
    dy=y2-y1
    if abs(dx)>=abs(dy):
        if dx>=0 and dy>=0:return 0
        elif dx<0 and dy>=0:return 3
        elif dx<0 and dy<0:return 4
        else:return 7
    else:
        if dx>=0 and dy>=0:return 1
        elif dx<0 and dy>=0:return 2
        elif dx<0 and dy<0:return 5
        else:return 6
def convert_to_zone0(x, y, zone):
    if zone==0:
        return x, y
    elif zone==1:
        return y, x
    elif zone==2:
        return y, -x
    elif zone==3:
        return -x, y
    elif zone==4:
        return -x, -y
    elif zone==5:
        return -y, -x
    elif zone==6:
        return -y, x
    elif zone==7:
        return x, -y

def convert_from_zone0(x, y, zone):
    if zone==0:
        return x, y
    elif zone==1:
        return y, x
    elif zone==2:
        return -y, x
    elif zone==3:
        return -x, y
    elif zone==4:
        return -x, -y
    elif zone==5:
        return -y, -x
    elif zone==6:
        return y, -x
    elif zone==7:
        return x, -y
def drawingDiamond(x,y):
    glColor3f(*diamond_rgb)
    width = 10 
    height=14  
    drawingLine(x, y + height, x + width, y)
    drawingLine(x + width, y, x, y - height)
    drawingLine(x, y - height, x - width, y)
    drawingLine(x - width, y, x, y + height)



def drawingLine(x1,y1,x2,y2):
    zone=zonefind(x1,y1,x2,y2)
    x1z,y1z=convert_to_zone0(x1,y1,zone)
    x2z,y2z=convert_to_zone0(x2,y2,zone)
    dx=x2z-x1z
    dy=y2z-y1z
    d=2*dy-dx
    incrE=2*dy
    incrNE=2*(dy-dx)
    x=x1z
    y=y1z
    while x<=x2z:
        rx,ry=convert_from_zone0(x,y,zone)
        glBegin(GL_POINTS)
        glVertex2i(rx,ry)
        glEnd()
        if d>0:
            d+=incrNE
            y+=1
        else:
            d+=incrE
        x+=1


def drawingCatcher():
    if is_game_over:
        glColor3f(1,0,0) 
    else:
        glColor3f(1,1,1)
    by=50
    ty=by+catcher_height
    lx=catcher_x_pos
    rx=lx+catcher_width
    drawingLine(lx,by,lx+20,ty)
    drawingLine(lx+20,ty,rx-20,ty)
    drawingLine(rx-20,ty,rx,by)
    drawingLine(lx,by,rx,by)

def draw_button(x,y,s,sym):
    if sym=="arrow":
        glColor3f(0,1,1)
        drawingLine(x+s,y+s,x,y)
        drawingLine(x,y,x+s,y-s)
        drawingLine(x+s,y-s,x+s,y+s)
    elif sym=="cross":
        glColor3f(1,0,0)
        drawingLine(x-s,y+s,x+s,y-s)
        drawingLine(x-s,y-s,x+s,y+s)
    elif sym=="pause":
        glColor3f(1,0.6,0)
        drawingLine(x-5,y+s,x-5,y-s)
        drawingLine(x+5,y+s,x+5,y-s)
    elif sym=="play":
        glColor3f(1,0.6,0)
        drawingLine(x-5,y+s,x+8,y)
        drawingLine(x+8,y,x-5,y-s)
        drawingLine(x-5,y-s,x-5,y+s)


def newDia():
    global diamond_x_pos,diamond_y_pos,diamond_rgb,score,fall_spd,skip_DD
    diamond_x_pos=random.randint(100,700)
    diamond_y_pos=580
    r=random.uniform(0.5,1.0)
    g=random.uniform(0.5,1.0)
    b=random.uniform(0.5,1.0)
    diamond_rgb=[r,g,b]
    score+=1
    fall_spd+=0.3
    skip_DD = True

    print("Score:",score)

def end_game():
    global is_game_over
    if not is_game_over:
        is_game_over=True
        print("Game Over! Final Score:",score)

def restart_game():
    global is_game_over,pause,score,fall_spd,catcher_x_pos
    is_game_over=False
    pause=False
    score=0
    fall_spd=2.0
    catcher_x_pos=350
    diamond_x_pos = random.randint(100, 700)
    diamond_y_pos = 580
    r = random.uniform(0.5, 1.0)
    g = random.uniform(0.5, 1.0)
    b = random.uniform(0.5, 1.0)
    diamond_rgb = [r, g, b]
    print("Starting Over")

def collision_chk(ax,ay,aw,ah,bx,by,bw,bh):

    return ax<bx+bw and ax+aw>bx and ay<by+bh and ay+ah>by


def toggle_pause():
    global pause
    pause=not pause
def refresh_scrn():
    global diamond_y_pos
    global last_frame_time
    global skip_DD

    t_now = time.time()
    time_diff = t_now - last_frame_time
    last_frame_time = t_now

    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()

    if (not pause):
        if (not is_game_over):
            move_distance = fall_spd * time_diff * 60
            diamond_y_pos = diamond_y_pos - move_distance

            if diamond_y_pos < 50:
                bx_left = catcher_x_pos
                bottom_bx = 50
                box_w = catcher_width
                box_h = catcher_height
                dia_x = diamond_x_pos - 15
                dia_y = diamond_y_pos - 15

                if collision_chk(bx_left, bottom_bx, box_w, box_h, dia_x, dia_y, 30, 30):
                    newDia()
                else:
                    end_game()

    if skip_DD:
        skip_DD = False  
    else:
        if not is_game_over:
            drawingDiamond(diamond_x_pos, int(diamond_y_pos))

    drawingCatcher()
    draw_button(*button_loc["restart"],"arrow")
    draw_button(*button_loc["pauseplay"],"pause" if not pause else "play")
    draw_button(*button_loc["quitting"],"cross")
    glutSwapBuffers()

def handle_mouse(button,state,x,y):
    if state!=GLUT_DOWN:return
    y=scrn_hei-y
    for btn_key in button_loc:
        b_x,b_y,b_size=button_loc[btn_key]
        if x>=b_x-b_size and x<=b_x+b_size and y>=b_y-b_size and y<=b_y+b_size:
            if btn_key=="restart":
                restart_game()
            elif btn_key=="pauseplay":
                toggle_pause()
            elif btn_key=="quitting":
                print(f"Goodbye! Score =",score)
                glutLeaveMainLoop()

def key_touching(key,x,y):
    global catcher_x_pos
    if (pause==True) or (is_game_over==True):return

    if key==GLUT_KEY_LEFT:
        if catcher_x_pos>10:
            catcher_x_pos=catcher_x_pos-20
    elif key==GLUT_KEY_RIGHT:
        right_edge=catcher_x_pos+catcher_width
        if right_edge<screen_width-10:
            catcher_x_pos=catcher_x_pos+20

def frame_tick():
    glutPostRedisplay()

def init():
    glClearColor(0.1,0.1,0.1,1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0,screen_width,0,scrn_hei)
    glMatrixMode(GL_MODELVIEW)



glutInit()
glutInitWindowSize(screen_width,scrn_hei)
glutInitWindowPosition(100,100)
glutInitDisplayMode(GLUT_DOUBLE|GLUT_RGB)
glutCreateWindow(b"")
init()
glutDisplayFunc(refresh_scrn)
glutIdleFunc(frame_tick)
glutSpecialFunc(key_touching)
glutMouseFunc(handle_mouse)
glutMainLoop()
