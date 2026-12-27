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
    You probably don't know about pycurses; that's a very, very old library that hasn't been maintained for a long time
    EScurses is much newer than it, which means you don't have to worry about it suddenly being abandoned
    But the author also has to go to school QAQ (I'm just a fifth-grade kid)

> I don't have a MacBook because it's not a common thing, it's too expensive, at least for me
> So... if you have a MacBook, help me test whether this library can be used on macOS
> I need help :)

## Documentation
First, if you're a Linux user, I have to teach you a function
  - **`checkTTY()`**
    This function is used to detect whether you're in a tty environment. Whether you want blocking input or non-blocking input, you need to use this function to check the environment
    When it returns `True`, it means you really are in a tty environment, but if it returns `False`, that means you may not be in a pure tty environment, which could cause blocking to malfunction

Then there are the following functions
  - **`getTerminalSize()`**
    This function returns a tuple; its first element is the screen's length (calculated in characters), and the second element is the screen's width
  - **`initProg()`**
    It is responsible for initializing `_maxScreenWidth` and `_maxScreenHeight`, as well as disabling tty line buffering and other initialization work
  - **`exitProg()`**
    Used to exit the game; responsible for restoring the cursor, clearing the screen again, and restoring the tty environment and other restoration work
  - **`enableDRC()`**
    Used to enable the DRC screen-clearing algorithm
    DRC stands for Dirty Rectangle Clearing, a brand-new self-developed algorithm, a variant of dirty rectangle rendering, mainly used to prevent screen flicker
  - **`disableDRC()`**
    Used to disable the DRC screen-clearing algorithm
    When called, it changes the screen-clearing algorithm to directly clearing the whole screen, suitable for those stubborn people
  - **`clear()`**
    Very simple, it just clears the screen, but it seems not so simple after all
    It contains a new variant of dirty rectangle rendering that I invented myself: dirty rectangle clearing
    Simply put, it records which rows were dirty rows just now, and when called, it clears those dirty rows
    This is an algorithm I completely invented myself, celebrate! 🎉
  - **`getch(nodelay=True)`**
    The hardest one to implement, because it includes both Windows input and Linux input, and both systems' input have separate blocking and non-blocking versions, controlled by the `nodelay` parameter, which defaults to `True`
    If you enable non-blocking input, then when you haven't pressed any key, it will return `None`
    On Linux, it is only guaranteed to work within a pure tty
    And as for how to get the function keys pressed, you can use the function key mapping table we prepared for you
    You can use it like this; note that both Windows and Linux use KEYMAP
    ```python
    ch = escurses.getch()
    if ch == escurses.KEYMAP['KEYUP']:  # KEYUP is the up arrow; similarly there are KEYDOWN, F11, etc., all uppercase, no underscores
      # Put your code here
      pass
    ```
  - **`checkTrueColor()`**
    It returns a boolean value, which represents whether the terminal supports true color; `True` means it supports true color, and `False` means it does not
    Terminals that support true color can display RGB-colored characters in the terminal; if calling it returns `True`, then you can use RGB functions such as `drawRGBChar`
  - **`forceEnableTrueColor()`**
    When you are absolutely certain that your terminal really supports true color, but `checkTrueColor()` is completely blind and can't see it, then you can use this function to force-enable true color
  - **`drawChar(x, y, char, color)`**
    It draws a character you pass in at the specified `x` and `y`, and then that's it, just that simple
    As for its principle... well, I can explain
    Actually, we also have an internal variable `_screen`, which is an array storing the character corresponding to each position. When you call this function, it combines the character you pass in with the coordinates you pass in into a tuple and puts it into the corresponding position in this array, but the coordinates of the top-left corner of the screen are actually (1,1) rather than (0,0), which needs attention
    We thoughtfully swapped `x` and `y` for you, because in actual drawing it's `y` first and `x` second, but we don't want you to suffer, so we swapped `x` and `y` in this function
    And when you pass the corresponding parameter to `color`, you can change the character's color; the color constants are already built into the library, such as `COLORRED`, and the default value of this parameter is `COLORDEFAULT`
  - **`drawStr(x, y, string, color)`**
    Internally it calls `drawChar` one by one; `x` and `y` are the starting coordinates of the string, printed from left to right, and the parameters are the same as `drawChar`
  - **`drawRGBChar(x, y, char, r, g, b)`**
    This is an advanced version of `drawChar()`; it can draw characters using RGB. If your terminal doesn't support RGB, it will automatically degrade to colorless output. You can use it like this
    ```python
    escurses.drawRGBChar(0, 0, '@', 255, 180, 0) # Draw an orange @
    ```
  - **`drawRGBStr(x, y, string, r, g, b)`**
    The principle is the same as `drawStr()`, because when I wrote the code I actually just copied the code of `drawStr()` and changed it a few times and was done
    It internally calls `drawRGBChar()`, and you can use RGB to draw strings
  - **`refresh()`**
    Calling this function will iterate through the characters in the `_screen` array one by one and draw them to the screen, but not all of them, because dirty rectangle rendering is actually used here to save performance
  - **`cursorEcho(echo)`**
    When you pass `False` to `echo`, this hides your cursor
    If you pass `True`, the cursor shows up again
  - **`frameStart()`**
    If you want to control the frame rate, you can try this; call it at the beginning of each main loop, and remember it must be at the very, very beginning, with no other code before it. Then use it together with `sleepForFrame()` to control the frame rate
  - **`sleepForFrame(fps)`**
    It will control the frame rate to the frame rate you pass in by pausing slightly, which is a good thing for some people who don't want to manually write a lot of calculations
  - **`drawImage(x, y, imageArray)`**
    You can pass in an array to use it; it will draw this array to the screen, starting from the top-left corner as the origin
    One of your arrays should look like this
    ```python
    image = [
      [(' '), ('#', escurses.COLORRED), (' ')],                        # Each character should be a tuple
      [('#', escurses.COLORYELLOW), (' '), ('#', escurses.COLORBLUE)], # A character can carry a color or not
      [(' '), ('#', escurses.COLORGREEN), (' ')]
    ]
    ```
  - **`drawRGBImage(x, y, imageArray)`**
    This function is the RGB variant of `drawImage()`; similarly, when true color is not supported it degrades to the default color, and it also supports the arrays of ordinary `drawImage()`
    One of your arrays should look like this
    ```python
    image = [
      [(' '), ('#', 255, 0, 0), (' ')],              # Each character that should use RGB should be like this: (character, R, G, B)
      [('#', 255, 255, 0), (' '), ('#', 0, 0, 255)],
      [(' '), ('#', 0, 255, 0), (' ')]
    ]
    ```
  - **`theLifeAndEverythingAndUniverseUltimateAnswer()`**
    I admit its function name is really long; this is an easter egg function, and no matter how you call it, it always returns 42

That's basically all of it. Wish you can make good games!

***Translated By DeepSeek***