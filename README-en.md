# Escurses
A Python library that lets you make terminal games

[Go to homepage](./README.md)

## Why should you choose Escurses?
  - **Cross-platform support**
    It can be used on Windows and on Linux
    So you don't have to worry about this library being incompatible with your system, unless you're using macOS
  - **Easy to use**
    You just need to download it and drop it into your code directory, and then you can use it!
  - **Maintained**
    You probably don't know about pycurses, that's a very very old library that hasn't been maintained for a long time
    EScurses is much newer than it, which means you can rest assured that it won't suddenly stop being updated
    But the author also has to go to school QAQ (I'm just a fifth-grade kid)

> I don't have a MacBook because it's not a common thing, it's too expensive, at least for me
> So... if you have a MacBook, help me test whether this library works on macOS
> I need help :)

## Documentation
First of all, if you're a Linux user, I have to teach you a function
  - **`linuxTerminalCheck()`**
      This function is used to detect whether you are in a tty environment. Whether you want blocking input or non-blocking input, you need to use this function to check the environment
      When it returns `True`, it means you really are in a tty environment, but if it returns `False`, it means you may not be in a pure tty environment, which may cause blocking to malfunction

Then there are the following functions
  - **`getTerminalSize()`**
    This function returns a tuple whose first element is the length of the screen (calculated in characters) and whose second element is the width of the screen
  - **`initGame()`**
    It is responsible for initializing `_maxScreenWidth` and `_maxScreenHeight`. Of course, I don't recommend using these two variables directly in your game, as they are internal variables
  - **`clear()`**
    Very simple, it just clears the screen, but maybe not so simple after all
    It contains a new variant of dirty rectangle rendering that I invented myself: dirty rectangle clearing
    Simply put, it records which lines were dirty lines just now, and clears these dirty lines when called
    This is an algorithm I completely invented myself. Celebrate! 🎉
  - **`getch(nodelay=True)`**
    The hardest one to implement, because it includes both Windows input and Linux input, and the input on both systems has its own blocking and non-blocking versions, controlled by the `nodelay` parameter, which defaults to `True`
    If you enable non-blocking input, then when you haven't pressed any key, it will return `None`
    On Linux, it is only guaranteed to work within a pure tty
    And as for how to get the function key that was pressed, you can use the function key mapping table we prepared for you
    You can use it like this. Note that both Windows and Linux use KEYMAP
    ```python
    ch = escurses.getch()
    if ch == escurses.KEYMAP['KEYUP']:  # KEYUP is the up arrow, similarly there are KEYDOWN, F11, etc., all uppercase, no underscores
      # Put your code here
      pass
    ```
  - **`drawChar(x, y, char, color)`**
    It draws a character you pass in at the specified `x` and `y`, and then that's it, just that simple
    As for its principle... well, I can explain it
    Actually, we also have an internal variable `_screen`, which is an array that stores the character corresponding to each position. When you call this function, it combines the character you pass in with the coordinates you pass in into a tuple and puts it into the corresponding position in this array, but the coordinates of the top-left corner of the screen are actually (1,1) rather than (0,0), which needs to be noted
    We thoughtfully swapped `x` and `y` for you, because in actual drawing it's `y` first and `x` after, but we don't want you to suffer, so we swapped `x` and `y` in this function
    Also, when you pass the corresponding parameter to color, you can change the color of the character. The color constants are already built into the library, such as `COLORRED`, and the default value of this parameter is `COLORDEFAULT`
  - **`drawStr(x, y, string, color)`**
    Internally it calls `drawChar` one by one. `x` and `y` are the starting coordinates of the string, printed from left to right, and the parameters are similar to those of `drawChar`
  - **`refresh()`**
    Calling this function will iterate through the characters in the `_screen` array one by one and draw them to the screen, but not all of them, because dirty rectangle rendering is actually used here to save performance
  - **`cursorEcho(echo)`**
    When you pass `False` to `echo`, this hides your cursor
    If you pass `True`, the cursor is shown again
  - **`exitGame()`**
    Used to exit the game
  - **`frameStart()`**
    If you want to control the frame rate, you can try this. Call it at the beginning of each main loop. Be sure to call it at the very very beginning, with no other code before it. Then use it together with `sleepForFrame()` to control the frame rate
  - **`sleepForFrame`**
    It controls the frame rate to the frame rate you pass in by pausing slightly. This is a great thing for some people who don't want to manually write a lot of calculations
  - **`theLifeAndEverythingAndUniverseUltimateAnswer()`**
    I admit its function name is really long. This is an easter egg function. No matter how you call it, it will return 42

That's basically all the content. I wish you all can make good games!

*Translated by DeepSeek*