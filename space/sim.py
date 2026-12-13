"""A replay of the car's firmware in Python.

The command codes, the motor directions and the speed levels below are copied from
`Version1/Code/Code.ino` in elsayedelmandoh/self-driving-car. The firmware is an
ESP8266 web server that reads `?State=<code>` and drives an L298N through two PWM
channels. This module does the same arithmetic and then integrates the two wheel
speeds into a pose, so the same codes can be tried in a browser without hardware.

What this is not: it does not talk to the car, it has no camera, no sensors and no
motor feedback. The wheelbase and top speed are nominal assumptions, not measurements.
"""

# Speed levels from the firmware: command "0".."9" sets speedCar to these PWM values.
SPEED_LEVELS = {
    0: 400, 1: 470, 2: 540, 3: 610, 4: 680,
    5: 750, 6: 820, 7: 890, 8: 960, 9: 1023,
}

SPEED_COEFF = 3          # firmware: one side divided by this on the diagonal commands
MAX_PWM = 1023
WHEELBASE_M = 0.15       # nominal, not measured
TOP_WHEEL_SPEED_MPS = 0.45   # nominal: PWM 1023 at full battery, not measured

COMMAND_LABELS = {
    "F": "forward, both wheels",
    "B": "back, both wheels",
    "L": "State L calls goRight(): right wheel back, left wheel forward",
    "R": "State R calls goLeft(): right wheel forward, left wheel back",
    "I": "forward right: right wheel at a third, left wheel full",
    "G": "forward left: right wheel full, left wheel at a third",
    "J": "back right: right wheel at a third back, left wheel full back",
    "H": "back left: right wheel full back, left wheel at a third back",
    "S": "stop: both channels low",
}


def wheel_speeds(command, speed_car):
    """Return (left_pwm, right_pwm) as signed duties, mirroring Code.ino."""
    full = speed_car
    third = speed_car // SPEED_COEFF
    table = {
        "F": (full, full),
        "B": (-full, -full),
        "L": (-full, full),      # goRight()
        "R": (full, -full),      # goLeft()
        "I": (full, third),      # goAheadRight()
        "G": (third, full),      # goAheadLeft()
        "J": (-full, -third),    # goBackRight()
        "H": (-third, -full),    # goBackLeft()
        "S": (0, 0),
    }
    return table.get(command, (0, 0))


def step(pose, command, speed_car, seconds, dt=0.05):
    """Advance the pose (x, y, heading) under one command for a number of seconds."""
    left_pwm, right_pwm = wheel_speeds(command, speed_car)
    v_left = left_pwm / MAX_PWM * TOP_WHEEL_SPEED_MPS
    v_right = right_pwm / MAX_PWM * TOP_WHEEL_SPEED_MPS
    x, y, heading = pose
    t = 0.0
    while t < seconds - 1e-9:
        v = (v_left + v_right) / 2.0
        omega = (v_right - v_left) / WHEELBASE_M
        heading += omega * dt
        x += v * __import__("math").cos(heading) * dt
        y += v * __import__("math").sin(heading) * dt
        t += dt
    return (x, y, heading), (left_pwm, right_pwm)


def run_route(route, speed_level=5, dt=0.05):
    """Run a list of (command, seconds) pairs and return the trace and the totals."""
    speed_car = SPEED_LEVELS[speed_level]
    pose = (0.0, 0.0, 0.0)
    trace = [{"step": 0, "command": "start", "x": 0.0, "y": 0.0, "heading": 0.0,
              "left_pwm": 0, "right_pwm": 0}]
    distance = 0.0
    for index, (command, seconds) in enumerate(route, start=1):
        before = pose
        pose, (left_pwm, right_pwm) = step(pose, command, speed_car, seconds, dt=dt)
        distance += ((pose[0] - before[0]) ** 2 + (pose[1] - before[1]) ** 2) ** 0.5
        trace.append({"step": index, "command": command, "x": pose[0], "y": pose[1],
                      "heading": pose[2], "left_pwm": left_pwm, "right_pwm": right_pwm})
    return trace, {"pose": pose, "distance_m": distance, "speed_car": speed_car}


PRESET_ROUTE = [
    ("F", 1.0), ("I", 0.8), ("F", 0.6), ("S", 0.2),
    ("L", 0.5), ("F", 0.8), ("G", 0.8), ("B", 0.6), ("S", 0.2),
]
