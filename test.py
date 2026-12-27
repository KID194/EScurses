import escurses
from random import randint
escurses.cursorEcho(False)
escurses.initProg()
width, height = escurses.getTerminalSize()
player = [width//2, height//2]
apple = [randint(0, width), randint(0, height)]
dirc = [0, 0]
playerImage = [
    [(' '), ('#', escurses.COLORRED), (' ')], # 每个字符都该是元组
    [('#', escurses.COLORYELLOW), (' '), ('#', escurses.COLORBLUE)], # 一个字符可以携带颜色也可以不携带颜色
    [(' '), ('#', escurses.COLORGREEN), (' ')]
]
while True:
    escurses.frameStart()
    escurses.clear()
    key = escurses.getch()
    if key:
        if key == escurses.KEYMAP['KEYUP']:
            dirc[1] = -1
            dirc[0] = 0
        if key == escurses.KEYMAP['KEYDOWN']:
            dirc[1] = 1
            dirc[0] = 0        
        if key == escurses.KEYMAP['KEYLEFT']:
            dirc[0] = -1
            dirc[1] = 0
        if key == escurses.KEYMAP['KEYRIGHT']:
            dirc[0] = 1
            dirc[1] = 0
        if key == 'q':
            break
    player[0] += dirc[0]
    player[1] += dirc[1]
    escurses.forceEnableTrueColor()
    escurses.drawRGBImage(player[0], player[1], playerImage)
    escurses.drawRGBChar(apple[0], apple[1], '@', 255, 0, 0)
    if player == apple:
        apple = [randint(0, width), randint(0, height)]
    escurses.refresh()
    escurses.sleepForFrame(20)
escurses.exitProg()