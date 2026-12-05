# Escurses
A Python library that lets you make terminal games

[Go to homepage](./README.md)

## Why should you choose Escurses?
  - **Cross-platform support**
    It works on Windows and on Linux
    So you don't have to worry about the library being incompatible with your system, unless you're using macOS
  - **Easy to use**
    You just need to download it and drop it into your code directory, and then you can use it!
  - **Maintained**
    You probably don't know about pycurses, that's a very very old library that hasn't been maintained for a long time
    EScurses is much newer than it, which means you don't have to worry about it suddenly stopping updates
    But the author also has to go to school QAQ (I'm just a fifth-grade kid)

> I don't have a MacBook because it's not a common thing, it's too expensive, at least for me
> So... if you have a MacBook, help me test whether this library works on macOS
> I need help :)

## Documentation
First of all, if you're a Linux person, I have to teach you a function
  - **`checkTTY()`**
    This function is used to detect whether you are in a tty environment. Whether you want blocking input or non-blocking input, you need to use this function to check the environment
    When it returns `True`, it means you are indeed in a tty environment, but if it returns `False`, it means you may not be in a pure tty environment, which may cause blocking issues
  - **Deprecated: `linuxTerminalCheck()`**
    Has the same effect as `checkTTY()`, and will be removed in a future version. Please update your code in time to match the new API

Then there are the following functions
  - **`getTerminalSize()`**
    This function returns a tuple, whose first element is the length of the screen (calculated in characters), and the second element is the width of the screen
  - **`initProg()`**
    It is responsible for initializing `_maxScreenWidth` and `_maxScreenHeight`, as well as disabling tty line buffering and other initialization work
  - **`exitProg()`**
    Used to exit the game, responsible for restoring the cursor, clearing the screen again, and restoring the tty environment and other restoration work
  - **Deprecated: `initGame()`**
    Deprecated, please use `initProg()` instead, but you can still use this function until it is removed. It will directly call `initProg()`
    It may be removed in the next version, so you need to update your code as soon as possible to match the new API
  - **Deprecated: `exitGame()`**
    Deprecated, please use `exitProg()` instead, but you can still use this function until it is removed. It will directly call `exitProg()`
    It may be removed in the next version, so you need to update your code as soon as possible to match the new API
  - **`enableDRC()`**
    Used to enable the DRC clearing algorithm
    DRC stands for Dirty Rectangle Clearing. It is a brand-new self-developed algorithm, a variant of dirty rectangle rendering, mainly used to prevent screen flickering
  - **`disableDRC()`**
    Used to disable the DRC clearing algorithm
    When called, it changes the clearing algorithm to directly clear the entire screen, suitable for those stubborn people
  - **`clear()`**
    Very simple, it just clears the screen, but it seems not so simple
    This contains a new variant of dirty rectangle rendering that I invented myself: dirty rectangle clearing
    Simply put, it records which lines were dirty just now, and clears these dirty lines when called
    This is completely an algorithm I invented myself, celebrate! 🎉
  - **`getch(nodelay=True)`**
    The hardest one to implement, because it includes both Windows input and Linux input, and the input on both systems has separate blocking and non-blocking versions, controlled by the `nodelay` parameter, which defaults to `True`
    If you enable non-blocking input, then when you haven't pressed any key, it will return `None`
    On Linux, it is only guaranteed to work within a pure tty
    And as for how to get the function keys pressed, you can use the function key mapping table we prepared for you
    You can use it like this. Note that both Windows and Linux use KEYMAP
    ```python
    ch = escurses.getch()
    if ch == escurses.KEYMAP['KEYUP']:  # KEYUP is the up arrow, similarly there are KEYDOWN, F11, etc., all in uppercase, no underscores
      # put your code here
      pass
    ```
  - **`checkTrueColor()`**
    It returns a boolean value, which represents whether the terminal supports true color. When it is `True`, it means true color is supported, and when it is `False`, it means true color is not supported
    Terminals that support true color can display characters with RGB colors in the terminal. If calling it returns `True`, then you can use RGB functions such as `drawRGBChar`
  - **`drawChar(x, y, char, color)`**
    It draws the character you pass in at the specified `x` and `y`, and then that's it, it's that simple
    As for its principle... well, I can explain it
    Actually, we also have an internal variable `_screen`, which is an array that stores the character corresponding to each position. When you call this function, it combines the character you pass in with the coordinates you pass in into a tuple and puts it into the corresponding position in this array, but the coordinates of the top-left corner of the screen are actually (1,1) rather than (0,0), which needs attention
    We thoughtfully swapped `x` and `y` for you. This is because during actual drawing, `y` comes first and `x` comes after, but we don't want you to suffer, so we swapped `x` and `y` in this function
    And also, when you pass the corresponding parameter to color, you can change the color of the character. Color constants are already built into the library, such as `COLORRED`. The default value of this parameter is `COLORDEFAULT`
  - **`drawStr(x, y, string, color)`**
    Internally calls `drawChar` one by one. `x` and `y` are the starting coordinates of the string, printed from left to right. The parameters are the same as `drawChar`
  - **`drawRGBChar(x, y, char, r, g, b)`**
    This is an advanced version of `drawChar()`. It can draw characters using RGB. If your terminal does not support RGB, it will automatically downgrade to colorless output. You can use it like this
    ```python
    escurses.drawRGBChar(0, 0, '@', 255, 180, 0) # Draw an orange @
    ```
  - **`drawRGBStr(x, y, string, r, g, b)`**
    The principle is the same as `drawStr()`, because when I was writing the code, I actually just copied the code of `drawStr()` and changed it a bit
    It internally calls `drawRGBChar()`, and you can use RGB to draw strings
  - **`refresh()`**
    Calling this function will iterate through the characters in the `_screen` array one by one and draw them to the screen, but not all of them, because dirty rectangle rendering is actually used here to save performance
  - **`cursorEcho(echo)`**
    When you pass `False` to `echo`, this hides your cursor
    If you pass `True`, the cursor will be shown again
  - **`frameStart()`**
    If you want to control the frame rate, you can try this. Call it at the beginning of each main loop. Be sure to call it at the very very very beginning, with no other code before it. Then use it together with `sleepForFrame()` to control the frame rate
  - **`sleepForFrame`**
    It controls the frame rate to the frame rate you pass in by pausing slightly. This is a great thing for some people who don't want to manually write a lot of calculations
  - **`theLifeAndEverythingAndUniverseUltimateAnswer()`**
    I admit its function name is really long. This is an easter egg function. No matter how you call it, it will return 42

This is basically all the content. I wish you can make good games!

***Translated by DeepSeek***