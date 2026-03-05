from py_compile import main

import glfw
from OpenGL.GL import *
import sys

def main():
    if not glfw.init():
        sys.exit()

    window = glfw.create_window(800, 600, "Casa Peppa", None, None)

    if not window:
        glfw.terminate()
        sys.exit()

    glfw.make_context_current(window)

    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)

        glClearColor(0.0, 0.0, 1.0, 1.0)

        glColor3f(0, 1, 0)
        glBegin(GL_QUADS)
        glVertex2f(-1.0, -1.0)
        glVertex2f(-1.0, -0.45)
        glVertex2f(1.0, -0.45)
        glVertex2f(1.0, -1.0)
        glEnd()

        glColor3f(1.0, 1.0, 0.0)
        glBegin(GL_QUADS)
        glVertex2f(-0.4, -0.45)
        glVertex2f(0.4, -0.45)
        glVertex2f(0.4, 0.45)
        glVertex2f(-0.4, 0.45)
        glEnd()

        glColor3f(1.0, 0.0, 0.0)
        glBegin(GL_TRIANGLES)
        glVertex2f(-0.4, 0.45)
        glVertex2f(0.4, 0.45)
        glVertex2f(0.0, 0.85)
        glEnd()

        glColor3f(0.72, 0.52, 0.04)
        glBegin(GL_QUADS)
        glVertex2f(-0.4, -0.45)
        glVertex2f(-0.4, -0.25)
        glVertex2f(-0.25, -0.25)
        glVertex2f(-0.25, -0.45)
        glEnd()

        glColor3f(1.0, 1.0, 1.0)
        glBegin(GL_QUADS)
        glVertex2f(-0.15, -0.15)
        glVertex2f(-0.15, 0.25)
        glColor3f(0.0, 0.0, 0.0)
        glVertex2f(0.0, 0.25)
        glVertex2f(0.0, -0.15)
        glEnd()

        glColor3f(1.0, 1.0, 1.0)
        glBegin(GL_QUADS)
        glVertex2f(0.05, -0.15)
        glVertex2f(0.05, 0.25)
        glColor3f(0.0, 0.0, 0.0)
        glVertex2f(0.20, 0.25)
        glVertex2f(0.20, -0.15)
        glEnd()

        glColor3f(1.0, 1.0, 0.0)
        glBegin(GL_QUADS)
        glVertex2f(0.06, -0.14)
        glVertex2f(0.06, 0.24)
        glVertex2f(0.19, 0.24)
        glVertex2f(0.19, -0.14)
        glEnd()

        glColor3f(1.0, 1.0, 0.0)
        glBegin(GL_QUADS)
        glVertex2f(-0.14, -0.14)
        glVertex2f(-0.14, 0.24)
        glVertex2f(-0.01, 0.24)
        glVertex2f(-0.01, -0.14)
        glEnd()

        glEnable(GL_POINT_SMOOTH)
        # glHint(GL_POINT_SMOOTH_HINT, GL_NICEST)

        glColor3f(0.0, 0.0, 0.0)
        glPointSize(5)
        glBegin(GL_POINTS)
        glVertex2f(-0.275, -0.35)
        glEnd()

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()  