import pgzrun

WIDTH = 600
HEIGHT = 500

cat = Actor("cat")
cat.pos = 100,100

mouse = Actor("mouse")
mouse.pos =200,200

def draw():
    screen.blit("L4/images/background.png",(0,0))
    cat.draw()
    mouse.draw()

pgzrun.go()