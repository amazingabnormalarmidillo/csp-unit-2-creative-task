from cmu_graphics import *

background = Rect(0, 0, 400, 400, fill=gradient(rgb(212, 252, 255),rgb(191, 241, 255)))

ray1= Polygon(0, 0, 400, 50, 400, 100, opacity=50, fill=gradient(rgb(255, 233, 27), rgb(255, 218, 27), rgb(255, 157, 27), start='right'))
ray2= Polygon(0, 0, 400, 150, 400, 200, opacity=50, fill=gradient(rgb(255, 233, 27), rgb(255, 218, 27), rgb(255, 157, 27), start='right'))
ray3= Polygon(0, 0, 400, 250, 400, 300, opacity=50, fill=gradient(rgb(255, 233, 27), rgb(255, 218, 27), rgb(255, 157, 27), start='right'))

sun = Circle(0, 0, 75, fill=gradient(rgb(255, 233, 27), rgb(255, 218, 27), rgb(255, 157, 27)))

ground = Rect(0, 300, 400, 100, fill=rgb(160, 201, 0))

Polygon(190, 75, 190, 60, 180, 60, 180, 50, 200, 50, 200, 75, 260, 100, 250, 105)
Polygon(190, 75, 200, 75, 160, 140, 170, 250, 200, 340, 190, 350, 160, 250, 150, 140)     
Polygon(152, 160, 95, 170, 80, 190, 92, 195, 100, 175, 155, 165)
Polygon(155, 185, 120, 190, 123, 199, 157, 190)
Polygon(159, 165, 195, 150, 200, 160, 160, 165)
Polygon(160, 165, 210, 195, 220, 235, 235, 240, 230, 245, 217, 239, 200, 200, 160, 170)
Polygon(159, 213, 128, 222, 128, 230, 158, 221)

egg = Oval(340, 350, 60, 70, border=rgb(141, 182, 198), fill=gradient('lightBlue','lightYellow', 'Pink', 'lightBlue','lightYellow', 'Pink', 'lightBlue','lightYellow', 'Pink', start='top'))
egg.visible = False
app.totalGrapes = 14

Label('click the grapes, dont click when the sun turns dark, find the secret!', 205, 375)

app.time = 350

Berrys = Group()
Rays = Group()
score = Label(0, 340, 20, size=20, font='cursive', bold=True)
scoreLabel = Label ('Grape Count  =', 270, 20, size=20, font='cursive', bold=True)

def grape(x, y):
    grape = Circle(x, y, 20, fill=gradient('plum','purple'))
    grape.green = 1
    grape.cd = 0
    Berrys.add(grape)

def light(y2, y3):
    light = Polygon(0, 0, 400, y2, 400, y3, opacity=50, fill=gradient(rgb(255, 233, 27), rgb(255, 218, 27), rgb(255, 157, 27), start='right'))
    Rays.add(light)

def Sunny():
    light(50, 100)
    light(150, 200)
    light(250, 300)
    light(350, 400)

def Bunch():
    grape(200, 200)
    grape(150, 140)
    grape(240, 115)
    grape(135, 240)
    grape(100, 175)
    grape(157, 190)
    grape(195, 150)
    grape(275, 135)
    grape(245, 175)
    grape(217, 239)
    grape(195, 260)
    grape(203, 300)
    grape(163, 283)
    grape(176, 340)
Bunch()
clicker = Arc(50, 350, 60, 30, 90, 180, fill='tan')
clicker2 = Circle(-200, -200, 5, visible=False)

def onMousePress(mouseX, mouseY):
    clicker2.centerX = mouseX
    clicker2.centerY = mouseY

    
def onMouseMove(mouseX, mouseY):
    clicker.centerX = mouseX
    clicker.centerY = mouseY

death =Label('Grape Gone Bad!', 200, 200, size=45, fill='red', font='montserrat')
Easter =Label('You found an Easter Egg!', 200, 200, size=30, fill='green', font='montserrat')
death.visible = False
Easter.visible = False

def onStep():
    app.time -= 1
    
    if app.time <= 0 and sun.fill == 'black':
        
        sun.fill=gradient(rgb(255, 233, 27), rgb(255, 218, 27), rgb(255, 157, 27))
        app.time = 350
        
    if app.time <= 0 and sun.fill==gradient(rgb(255, 233, 27), rgb(255, 218, 27), rgb(255, 157, 27)):
        sun.fill = 'black'
        app.time = 350
    
    if app.totalGrapes <= 0:
                app.totalGrapes = 14
                Bunch()
                
    for grape in Berrys:
        grape.cd -= 1
        if (grape.hitsShape(clicker2) and grape.fill == gradient(rgb(234, 245, 87),rgb(117, 201, 45)) and grape.cd < 0):
            Berrys.remove(grape)
            score.value += 1
            clicker2.centerX = -100
            print('hi')
            app.totalGrapes -= 1
            
        if (grape.hitsShape(clicker2) and grape.green == 1):
            grape.fill = gradient(rgb(234, 245, 87),rgb(117, 201, 45))
            grape.green += 1
            grape.cd = 10
            clicker2.centerX = -100
        if sun.fill == 'black':
            if clicker2.hitsShape (grape):
                death.visible = True
                Easter.visible = False
                score.value -= 1
                ray1.fill= 'black'
                ray2.fill= 'black'
                ray3.fill= 'black'
            elif clicker2.hitsShape(ground):
                Easter.visible = True
                death.visible = False
                egg.visible = True
        if sun.fill == gradient(rgb(255, 233, 27), rgb(255, 218, 27), rgb(255, 157, 27)):
            death.visible = False
            Easter.visible = False
            ray1.fill= 'yellow'
            ray2.fill= 'yellow'
            ray3.fill= 'yellow'

cmu_graphics.run()