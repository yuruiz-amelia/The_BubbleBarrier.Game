# Setup
app.background = gradient('lightBlue', 'skyBlue', 'steelBlue', start = 'top')
app.scene = 'title'
app.subscene = 1
app.frameCount = 0
app.learnsub = 1

# Count Down Label
countdownLabel = Label('', 200, 200, size=70, fill='gold', border='white', visible=False)

# Coral image setup 
app.url_healthycoral = 'cmu://1050146/39827359/cr2.png'
healthycoral = Image(app.url_healthycoral, 200, 400, width = 400, height = 400, align = 'bottom')
healthycoral.toBack()
healthycoral.opacity = 13

# Title page setup
title = Group(
    Label('BUBBLE', 200, 150, size=60, fill='navy', font='monospace'),
    Label('BARRIER', 200, 200, size=60, fill='navy', font='monospace'),
    Label('-Conserving the Ocean-', 200, 245, size=20, fill='mediumBlue', font='monospace'),
    Label('By: Amelia Zhang', 200, 30, size=15, font='monospace'),
    Label('Santa Catalina School 2028', 200, 50, size=15, font='monospace'),
    healthycoral
)

# Yay the drone :)
dronebody = Circle(200, 200, 20, fill='steelBlue', border='dimGray', borderWidth=4)
droneoutline = Circle(200, 200, 20, fill=None, border='black', borderWidth=1)
droneleg1 = Line(dronebody.centerX - 12, dronebody.centerY + 10, dronebody.centerX - 20, dronebody.centerY + 20, lineWidth=4)
droneleg2 = Line(dronebody.centerX + 12, dronebody.centerY + 10, dronebody.centerX + 20, dronebody.centerY + 20, lineWidth=4)
dronefoot1 = Circle(dronebody.centerX - 20, dronebody.centerY + 20, 4, fill='steelBlue', border='Black')
dronefoot2 = Circle(dronebody.centerX + 20, dronebody.centerY + 20, 4, fill='steelBlue', border='Black')
drone = Group(dronebody, droneleg1, droneleg2, dronefoot1, dronefoot2, droneoutline)
drone.visible = False

# Game Attack Variables 
app.attackradius = 40
attackBoost = Circle(drone.centerX, drone.centerY, 12, fill='springGreen', opacity=60, visible=False)
attackCircle = Circle(drone.centerX, drone.centerY, app.attackradius, fill='paleGreen', opacity=60, visible=False)

# Game 30 seconds timer
app.timer = 60
app.timerFrames = 0
gameTimer = Label('Time: ', 200, 30, size=30, fill='crimson', border='white', borderWidth=1, visible=False)

# Hit & Popped
app.o2hit = 0
app.score = 0
app.co2popped = 0

# Co2, O2, timer
scoreText = Label('Score:', 320, 25, size=18, fill='black', visible=False)
scoreLabel = Label('0', 368, 25, size=25, fill='black', visible=False)

co2Text = Label('CO2:', 328, 370, size=18, fill='black', visible=False)
co2Label = Label('0', 368, 370, size=25, fill='black', visible=False)

o2Text = Label('O2:', 40, 370, size=18, fill='black', visible=False)
o2Label = Label('0', 75, 370, size=25, fill='black', visible=False)


# Boost Speed Mode
app.droneSpeed = 4
app.droneFlash = 6

# Boost mode icons
flashIcon = Image('cmu://1050146/39881605/CompSci_Flash_FinalProject.png', 10, 10, width=40, height=40)
flashIcon.opacity = 40
flashIcon.visible = False


#Plus 2 mode icons
plus2Icon = Image('cmu://1050146/39881604/CompSci_+2Boost_FinalProject.png', 50, 10, width=40, height=40)
plus2Icon.opacity = 40
plus2Icon.visible = False

# Bubbles
co2Bubbles = []

for i in range(8):
    xc = randrange(0, 400)
    yc = randrange(0, 400)
    co2 = Group(
        Circle(xc, yc, 13, fill='white', opacity = 70),
        Circle(xc, yc, 10, fill='white', opacity = 75),
        Circle(xc, yc, 8, fill='white', opacity = 65)
        )
    co2.dy = randrange(1,3)
    co2.toBack()
    co2Bubbles.append(co2)
        

#oxygen bubbles
o2Bubbles = []

for i in range(3):
    x = randrange(0, 400)
    y = randrange(0, 400)
    o2 = Group(
        Circle(x, y, 10, fill='oliveDrab')
        )
    o2.dy = randrange(1,3)
    o2.visible = False
    o2Bubbles.append(o2)

#gamebt (Game Button)
rt1 = Rect(50, 300, 120, 40, fill='lightGreen', border='white', borderWidth = 5)
rtl1 = Label('Game', rt1.centerX, rt1.centerY, size=22, font='monospace')
gamebt = Group(rt1, rtl1)

#learnbt (Learn Button)
rt2 = Rect(230, 300, 120, 40, fill='lightGreen', border='white', borderWidth = 5)
rtl2 = Label('Learn', rt2.centerX, rt2.centerY, size=22, font='monospace')
learnbt = Group(rt2, rtl2)

# Game mode intro story Lines --> eg: "This is the year of" 
introGame1 = Label('', 200, 180, size=25, fill='white', font='montserrat', visible = False) #For the elif ladder
introGame2 = Label('', 200, 220, size=45, fill='white', font='monospace', visible = False) #For the elif --> labels

# Game Intro Backgrounds
app.url_sb1 = 'cmu://1050146/39891556/By+Amelia.png'
sb1 = Image(app.url_sb1, 200, 400, width = 400, height = 400, align = 'bottom')
sb1.toBack()
sb1.visible = False

app.url_sb2 = 'cmu://1050146/39891557/By+Amelia+(1).png'
sb2 = Image(app.url_sb2, 200, 400, width = 400, height = 400, align = 'bottom')
sb2.toBack()
sb2.visible = False

app.url_sb3 = 'cmu://1050146/39891558/By+Amelia+(2).png'
sb3 = Image(app.url_sb3, 200, 400, width = 400, height = 400, align = 'bottom')
sb3.toBack()
sb3.visible = False

app.url_sb4 = 'cmu://1050146/39891559/By+Amelia+(3).png'
sb4 = Image(app.url_sb4, 200, 400, width = 400, height = 400, align = 'bottom')
sb4.toBack()
sb4.visible = False

app.url_sb5 = 'cmu://1050146/39891560/By+Amelia+(4).png'
sb5 = Image(app.url_sb5, 200, 400, width = 400, height = 400, align = 'bottom')
sb5.toBack()
sb5.visible = False

app.url_sb6 = 'cmu://1050146/39891561/By+Amelia+(5).png'
sb6 = Image(app.url_sb6, 200, 400, width = 400, height = 400, align = 'bottom')
sb6.toBack()
sb6.visible = False

# pH value
phValue = Label(0.0, 290, 200, size=36, font='monospace', visible=False)

# Reveal pH Value Button
revealBtn = Rect(75, 330, 255, 28, fill='white', visible=False)
revealLabel = Label('Reveal Your pH Score', 200, 343, size=16, align='center', font='monospace', visible=False)

# Summary Background
app.url_recapbg = 'cmu://1050146/39917196/By+Amelia+(6).png'
recapbg = Image(app.url_recapbg, 200, 400, width = 400, height = 400, align = 'bottom')
recapbg.visible = False

# ph Value Background
app.url_phbg = 'cmu://1050146/39937365/By+Amelia+(7).png'
phbg = Image(app.url_phbg, 200, 400, width = 400, height = 400, align = 'bottom', visible=False)

phHomeBtnRect = Rect(50, 300, 120, 40, fill='lightGreen', border='white', borderWidth = 5)
phHomeBtnLabel = Label('Home', phHomeBtnRect.centerX, phHomeBtnRect.centerY, size=22, font='monospace')
phHomeBtn = Group(phHomeBtnRect, phHomeBtnLabel)
phHomeBtn.visible = False

phLearnBtnRect = Rect(230, 300, 120, 40, fill='lightGreen', border='white', borderWidth = 5)
phLearnBtnLabel = Label('Learn', phLearnBtnRect.centerX, phLearnBtnRect.centerY, size=22, font='monospace')
phLearnBtn = Group(phLearnBtnRect, phLearnBtnLabel)
phLearnBtn.visible = False

# Learn Scene
app.url_learn1 = 'cmu://1050146/39957874/By+Amelia+(9).png'
learn1 = Image(app.url_learn1, 200, 400, width = 400, height = 400, align = 'bottom', visible=False)

app.url_learn2 = 'cmu://1050146/39957890/By+Amelia+(10).png'
learn2 = Image(app.url_learn2, 200, 400, width = 400, height = 400, align = 'bottom', visible=False)

app.url_learn3 = 'cmu://1050146/39957894/By+Amelia+(11).png'
learn3 = Image(app.url_learn3, 200, 400, width = 400, height = 400, align = 'bottom', visible=False)

app.url_learn4 = 'cmu://1050146/39957897/By+Amelia+(12).png'
learn4 = Image(app.url_learn4, 200, 400, width = 400, height = 400, align = 'bottom', visible=False)

app.url_learn5 = 'cmu://1050146/39957898/By+Amelia+(13).png'
learn5 = Image(app.url_learn5, 200, 400, width = 400, height = 400, align = 'bottom', visible=False)

app.url_learn6 = 'cmu://1050146/39957899/By+Amelia+(14).png'
learn6 = Image(app.url_learn6, 200, 400, width = 400, height = 400, align = 'bottom', visible=False)

app.url_learn7 = 'cmu://1050146/39957901/By+Amelia+(15).png'
learn7 = Image(app.url_learn7, 200, 400, width = 400, height = 400, align = 'bottom', visible=False)

app.url_learn8 = 'cmu://1050146/39957904/By+Amelia+(8).png'
learn8 = Image(app.url_learn8, 200, 400, width = 400, height = 400, align = 'bottom', visible=False)

note = Label('Press Space = Continue', 200, 20, size=10, visible = False)

def hideAll():
    title.visible = False
    gamebt.visible = False
    learnbt.visible = False
    
    sb1.visible = False
    sb2.visible = False
    sb3.visible = False
    sb4.visible = False
    sb5.visible = False
    sb6.visible = False
    countdownLabel.visible = False
    
    recapbg.visible = False
    phbg.visible = False
    healthycoral.visible = False
    
    gameTimer.visible = False
    drone.visible = False
    flashIcon.visible = False
    plus2Icon.visible = False
    
    scoreText.visible = False
    scoreLabel.visible = False
    co2Text.visible = False
    co2Label.visible = False
    o2Text.visible = False
    o2Label.visible = False
    
    revealBtn.visible = False
    revealLabel.visible = False
    phValue.visible = False
    phHomeBtn.visible = False
    phLearnBtn.visible = False

    for co2 in co2Bubbles:
            co2.visible = False
    for o2 in o2Bubbles:
            o2.visible = False
            
    learn1.visible = False
    learn2.visible = False
    learn3.visible = False
    learn4.visible = False
    learn5.visible = False
    learn6.visible = False
    learn7.visible = False
    learn8.visible = False


# THE MAIN ONSTEP CODE
def onStep():
    hideAll()
    
    if app.scene == 'title':
        title.visible = True
        gamebt.visible = True
        learnbt.visible = True
        healthycoral.visible = True
        
        for co2 in co2Bubbles:
            co2.visible = True
            co2.centerY += co2.dy
            if co2.centerY > 400:
                co2.centerY = 0
        

# My elif ladder for the Game Intro    
    elif app.scene == 'gamemodeintro':
        
        for co2 in co2Bubbles:
            co2.visible = True
            co2.centerY += co2.dy
            if co2.centerY > 400:
                co2.centerY = 0
        
        if app.subscene == 1:
            sb1.visible = True
        elif app.subscene == 2:
            sb2.visible = True
        elif app.subscene == 3:
            sb3.visible = True
        elif app.subscene == 4:
            sb4.visible = True
        elif app.subscene == 5:
            sb5.visible = True
        elif app.subscene == 6:
            sb6.visible = True
        elif app.subscene == 7:
            countdownLabel.visible = True
            
            app.frameCount += 1
            secondspassed = int(app.frameCount / 30)
            countdownLabel.value = 5 - secondspassed
            
            if secondspassed >= 5:
                app.scene = 'game'
                
    elif app.scene == 'game':
        
        gameTimer.visible = True
        healthycoral.visible = True
        drone.visible = True
        
        scoreText.visible = True
        scoreLabel.visible = True
        co2Text.visible = True
        co2Label.visible = True
        o2Text.visible = True
        o2Label.visible = True
        
        flashIcon.visible = True
        plus2Icon.visible = True
        
        scoreLabel.value = app.score
        co2Label.value = app.co2popped
        o2Label.value = app.o2hit
        
        # +2 MODE
        if app.co2popped >= 20:
            pointsPerco2 = 2
            plus2Icon.opacity = 100
        else:
            pointsPerco2 = 1
            
        # Flash Mode
        if app.co2popped >= 35:
            app.droneSpeed = app.droneFlash
            flashIcon.opacity = 100
        
        # co2 and o2 
        for co2 in co2Bubbles:
            co2.visible = True
            co2.toFront()
            co2.centerY += co2.dy
            if co2.centerY > 400:
                app.score -= 1
                scoreLabel.value = app.score
                co2.centerY = 0
                co2.centerX = randrange(0, 400)
                
        for o2 in o2Bubbles:
            o2.visible = True
            o2.toFront()
            o2.centerY += o2.dy
            if o2.centerY > 400:
                o2.centerY = 0
                o2.centerX = randrange(0, 400)
                
        if attackCircle.visible:
            # co2 hits
            for co2 in co2Bubbles:
                dx = attackCircle.centerX - co2.centerX
                dy = attackCircle.centerY - co2.centerY
                if (dx*dx + dy*dy) ** 0.5 <= attackCircle.radius + 13:
                    app.score += 1
                    scoreLabel.value = app.score
                    co2Label.value = app.co2popped
                    app.co2popped += 1
                    co2.centerY = 0
                    co2.centerX = randrange(0, 400)
                    app.score += pointsPerco2
            
            for o2 in o2Bubbles:
                dx = attackCircle.centerX - o2.centerX
                dy = attackCircle.centerY - o2.centerY
                if (dx*dx + dy*dy) ** 0.5 <= attackCircle.radius + 13:
                    app.score -= 1
                    scoreLabel.value = app.score
                    o2Label.value = app.o2hit
                    app.o2hit += 1
                    o2.centerY = 0
                    o2.centerX = randrange(0, 400)
                
        app.timerFrames += 1
        app.timer = int(app.timerFrames / 30)
        gameTimer.value = 60 - app.timer
        
        if 60 - app.timer <= 5:
            gameTimer.fill = 'red'
            gameTimer.size = 60
            
        else:
            gameTimer.fill = 'crimson'
            gameTimer.size = 30
        
        if app.timer >= 60:
    
            app.finalCO2 = app.co2popped
            app.finalO2 = app.o2hit
            
            app.scene = 'summarypage'


    # Summary Page 1 (Not the pH value examination)
    elif app.scene == 'summarypage':
        
        # Score Count
        scoreLabel.visible = True
        
        # CO2 Count
        co2Label.visible = True
        
        # O2 Count
        o2Label.visible = True
        
        # Recap Background
        recapbg.visible = True
        recapbg.toBack()
        
        revealBtn.visible = True
        revealLabel.visible = True
        
        scoreLabel.centerX, scoreLabel.centerY = 285, 150
        co2Label.centerX, co2Label.centerY = 338, 208
        o2Label.centerX, o2Label.centerY = 310, 265
        
    # ph Reveal Page
    elif app.scene == 'phReveal':
        
        phbg.visible = True
        phbg.toBack()
        phValue.visible = True
        phValue.toFront()
        
        phHomeBtn.visible = True
        phLearnBtn.visible = True
    
    elif app.scene == 'learn':
    
        if app.learnsub == 1:
            learn1.visible = True
            note.visible = True
        elif app.learnsub == 2:
            learn2.visible = True
        elif app.learnsub == 3:
            learn3.visible = True
        elif app.learnsub == 4:
            learn4.visible = True
        elif app.learnsub == 5:
            learn5.visible = True
        elif app.learnsub == 6:
            learn6.visible = True
        elif app.learnsub == 7:
            learn7.visible = True
        elif app.learnsub == 8: 
            learn8.visible = True
            phHomeBtn.visible = True
            phHomeBtn.toFront()
            phHomeBtn.centerX = 170
            phHomeBtn.centerY = 50
            note.visible = False
    



# User Choose Game or Learn
def onMouseMove(x, y):
    if gamebt.contains(x, y):
        rt1.border = 'yellow'
    
    elif learnbt.contains(x, y):
        rt2.border = 'yellow'
    
    else:
        rt1.border = 'white'
        rt2.border = 'white'
        
    if phHomeBtn.contains(x, y):
        phHomeBtnRect.border = 'yellow'
    
    elif phLearnBtn.contains(x, y):
        phLearnBtnRect.border = 'yellow'
    
    else:
        phHomeBtnRect.border = 'white'
        phLearnBtnRect.border = 'white'
        
    
# Game Mode Press
def onMousePress(x, y):
    
    if app.scene == 'title' and gamebt.contains(x, y):
        app.scene = 'gamemodeintro'
        title.visible = False
        gamebt.visible = False
        learnbt.visible = False
        app.subscene = 1
    
    if app.scene == 'title' and learnbt.contains(x, y):
        for co2 in co2Bubbles:
            co2.visible = False
            
    if app.scene == 'summarypage' and revealBtn.contains(x, y):
        score = app.score
        
        if score >= 240: ph = 8.3
        elif score >= 230: ph = 8.2
        elif score >= 220: ph = 8.1
        elif score >= 200: ph = 8.0
        elif score >= 190: ph = 7.9
        elif score >= 175: ph = 7.8
        else: ph = 7.7
        
        phValue.value = ph
        
        app.scene = 'phReveal'
        
        revealBtn.visible = False
        revealLabel.visible = False
        recapbg.visible = False
        
        phbg.visible = True
        phbg.toBack()
        phValue.visible = True
        
        co2Label.visible = False
        o2Label.visible = False
        scoreLabel.visible = False
        
        return
        
    # Home Page
    elif app.scene == 'phReveal' and phHomeBtn.contains(x, y):
        app.scene = 'title'
        
        phValue.visible = False
        phHomeBtn.visible = False
        phLearnBtn.visible = False
        
        title.visible = True
        gamebt.visible = True
        learnbt.visible = True
        healthycoral.visible = True
        
    elif app.scene == 'learn' and phHomeBtn.contains(x, y):
        phHomeBtn.centerX = 170
        phHomeBtn.centerY = 50
        phHomeBtn.visible = True
        
        app.scene = 'title'
        
    elif app.scene == 'phReveal' and phLearnBtn.contains(x, y):
        phValue.visible = False
        phHomeBtn.visible = False
        phLearnBtn.visible = False
        
        app.scene = 'learn'
        app.learnsub = 1
        
      
    elif app.scene == 'title' and learnbt.contains(x, y):
        app.scene = 'learn'
        app.learnsub = 1
        
    else:
        phHomeBtnRect = Rect(50, 300, 120, 40, fill='lightGreen', border='white', borderWidth = 5, visible = False)
        phHomeBtnLabel = Label('Home', phHomeBtnRect.centerX, phHomeBtnRect.centerY, size=22, font='monospace', visible = False)
        
    
# Keys 
def onKeyPress(key):
    if app.scene == 'gamemodeintro' and key == 'space' and app.subscene < 7:
        app.subscene += 1
        
    elif app.scene == 'learn' and key == 'space' and app.learnsub < 8:
        app.learnsub += 1

#For the DRONE!
def onKeyHold(key):
    if 'left' in key:
        drone.centerX -= app.droneSpeed
    if 'right' in key:
        drone.centerX += app.droneSpeed
    if 'up' in key:
        drone.centerY -= app.droneSpeed
    if 'down' in key:
        drone.centerY += app.droneSpeed
        
    # Keep them on canvas, radius=20
    halfW = drone.width / 2
    halfH = drone.height / 2
    drone.centerX = max(halfW, min(400 - halfW, drone.centerX))
    drone.centerY = max(halfH, min(400 - halfH, drone.centerY))
        
    # Start Attack when "A" is pressed 
    if 'a' in key and app.scene == 'game':
        attackCircle.visible = True
        attackCircle.toFront()
        attackCircle.centerX = drone.centerX
        attackCircle.centerY = drone.centerY
    
def onKeyRelease(key):
    if key == 'a':
        app.attackActive = False
        attackCircle.visible = False