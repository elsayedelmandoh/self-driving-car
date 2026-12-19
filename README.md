# Wi-Fi Controlled Car

## Demo

**Live demo:** [elsayedelmandoh-small-car-sim.static.hf.space](https://elsayedelmandoh-small-car-sim.static.hf.space)

The car is driven over Wi-Fi: the ESP8266 runs a small web server and the app sends
`?State=<code>`. The page in `space/` runs the same codes through the same motor arithmetic as
`Version1/Code/Code.ino`, then integrates the two wheel speeds into a path you can watch.

What it does: it replays the firmware's command mapping (F, B, L, R, I, G, J, H, S and the speed
levels 0 to 9) and shows the resulting pose and trace.

What it does not do: it does not drive the car. There is no hardware, no camera and no sensor
input in the page, and no feedback from the motors. The wheelbase (0.15 m) and the top wheel speed
(0.45 m/s) are nominal assumptions, not measurements of this car, so the path is the shape the
commands produce, not a prediction of where the real car ends up.

The firmware's own mapping is kept exactly as written: `State=L` calls `goRight()` and `State=R`
calls `goLeft()`.

## Results

The preset route in `space/sim.py` (nine commands: forward, forward-right, forward, stop, then the
`L` turn, forward, forward-left, back, stop) at speed level 5, run through the replay:

| what | value |
| --- | --- |
| commands | 9 |
| distance travelled | 1.32 m |
| final pose | x 0.78 m, y -0.05 m |
| final heading | 126 degrees |
| speedCar | 750 |

`results/route-trace.csv` is the full trace, `results/summary.json` the totals with the assumptions,
and `results/route-path.png` the path. The page reports the same numbers for the same route.

## Table of Contents

- [Overview](#overview)
- [Components Used](#components-used)
- [Features](#features)
- [Installation](#installation)
- [Contributing](#contributing)
- [Author](#author)

## Overview

This project features a small car controlled via a Wi-Fi application using a NodeMCU ESP8266. The system integrates an L298N Motor Driver, gear motors, robot wheels, a battery holder, jumper wires, and Li-ion batteries for a fully functional remote-controlled vehicle.

Hugging Face: [esp8266-wifi-rover](https://huggingface.co/spaces/elsayedelmandoh/esp8266-wifi-rover) - the Space behind the demo.

## Components Used

- **NodeMCU ESP8266**: Microcontroller with built-in Wi-Fi capability.
- **L298N Motor Driver**: Controls the gear motors.
- **Gear Motors**: Drive the robot wheels.
- **Robot Wheels**: Attached to the car for movement.
- **Battery Holder**: Holds the Li-ion batteries.
- **Jumper Wires**: For electrical connections.
- **Li-ion Batteries**: Power source for the system.

## Features

- **Wi-Fi Control**: Operate the car remotely via a dedicated application.
- **Directional Movement**: Move forward, backward, left, and right.

## Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/wi-fi-controlled-car.git
   ```

2. **Setup the Hardware**

- Connect the NodeMCU ESP8266 to the L298N Motor Driver.
- Attach the gear motors and robot wheels.
- Install the Li-ion batteries in the battery holder.

3. **Upload Code to NodeMCU**

- Open the Arduino IDE and load the provided code.
- Select the correct board and port.
- Upload the code to the NodeMCU.

4. **Configure Wi-Fi Application**

- Set up the Wi-Fi application as per the instructions in the code comments.


## Contributing

Contributions are welcome! If you have suggestions, improvements, or additional content to contribute, feel free to open issues, submit pull requests, or provide feedback. 

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
