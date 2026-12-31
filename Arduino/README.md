# Arduino

Beginner projects that use code to control real lights, buttons, and knobs.

Each project has its own folder with an empty sketch (`.ino`) file for you to write your code in. "Sketch" is just the Arduino word for a program.

## Projects

Do these in order. The times are rough and add up to about an hour.

| Project | What you'll make | What you'll learn | Time |
| --- | --- | --- | --- |
| Setup | Plug in the board and open the Arduino IDE | Connecting and uploading | 10 min |
| [`Blink`](Blink) | A light on the board that turns on and off | `setup()`, `loop()`, `pinMode()`, `digitalWrite()`, `delay()` | 10 min |
| [`TrafficLight`](TrafficLight) | A green, yellow, and red traffic light | Building a circuit, using several pins, putting steps in order | 20 min |
| [`ButtonLight`](ButtonLight) | A light that turns on while you hold a button | `digitalRead()`, `if` / `else` | 20 min |
| [`DimmerKnob`](DimmerKnob) (bonus) | A knob that makes a light brighter or dimmer | `analogRead()`, `analogWrite()`, `map()` | If there's time |

## What you need

For each student or group:

- 1 Arduino Uno and USB cable
- 1 computer with the [Arduino IDE](https://www.arduino.cc/en/software)
- 1 breadboard and some jumper wires
- 3 LEDs (red, yellow, and green)
- 3 resistors, 220 ohm
- 1 push button
- 1 potentiometer (knob), 10k ohm, for the bonus project

## Setup

1. Plug the Arduino into the computer.
2. In the Arduino IDE, choose your board (Arduino Uno) and its port.
3. Open the `.ino` file in the project's folder.
4. Write your code, then click **Upload** (the arrow button).

The files start out empty, so they won't upload until you've added a `setup()` and a `loop()`.

**Unplug the Arduino before you build or change a circuit.**

## Wiring

The long leg of an LED goes toward the pin. The short leg goes toward GND (ground). Every LED needs its own resistor.

### Blink

No wiring needed! Use the light built into the board, called `LED_BUILTIN` in code.

### TrafficLight

- Red: pin 10 → resistor → LED → GND
- Yellow: pin 9 → resistor → LED → GND
- Green: pin 8 → resistor → LED → GND

Try this: green for 3 seconds, yellow for 1 second, red for 3 seconds, then repeat.

### ButtonLight

- LED: pin 8 → resistor → LED → GND
- Button: one side to pin 2, the other side to GND

Set the button's pin to `INPUT_PULLUP`. It will read `LOW` when the button is pressed and `HIGH` when it isn't.

### DimmerKnob

- LED: pin 9 → resistor → LED → GND
- Knob: one outside leg to 5V, the other outside leg to GND, and the middle leg to A0

The knob gives a number from 0 to 1023, but the LED's brightness goes from 0 to 255. Use `map()` to convert one to the other.
