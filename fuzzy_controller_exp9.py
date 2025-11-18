import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Step 1: Define fuzzy variables
daylight = ctrl.Antecedent(np.arange(0, 11, 1), 'daylight')   # 0 = dark, 10 = very sunny
time = ctrl.Antecedent(np.arange(0, 25, 1), 'time')           # 0–24 hours
brightness = ctrl.Consequent(np.arange(0, 101, 1), 'brightness')  # 0–100 %

# Step 2: Membership functions
daylight['dark'] = fuzz.trapmf(daylight.universe, [0, 0, 2, 4])
daylight['cloudy'] = fuzz.trimf(daylight.universe, [3, 5, 7])
daylight['bright'] = fuzz.trapmf(daylight.universe, [6, 8, 10, 10])

time['night'] = fuzz.trapmf(time.universe, [0, 0, 5, 7])
time['evening'] = fuzz.trimf(time.universe, [6, 12, 18])
time['day'] = fuzz.trapmf(time.universe, [12, 18, 24, 24])

brightness['low'] = fuzz.trimf(brightness.universe, [0, 0, 40])
brightness['medium'] = fuzz.trimf(brightness.universe, [30, 50, 70])
brightness['high'] = fuzz.trapmf(brightness.universe, [70, 80, 100, 100])

# Step 3: Define fuzzy rules
rules = [
    ctrl.Rule(daylight['dark'] & time['night'], brightness['high']),
    ctrl.Rule(daylight['dark'] & time['day'], brightness['medium']),
    ctrl.Rule(daylight['cloudy'] & time['evening'], brightness['medium']),
    ctrl.Rule(daylight['bright'] & time['day'], brightness['low']),
    ctrl.Rule(daylight['bright'] & time['night'], brightness['medium']),
    ctrl.Rule(daylight['cloudy'] & time['day'], brightness['medium']),
    ctrl.Rule(daylight['dark'] & time['evening'], brightness['high'])
]

# Step 4: Control system setup
light_ctrl = ctrl.ControlSystem(rules)
auto_light = ctrl.ControlSystemSimulation(light_ctrl)

# Step 5: Take user inputs
d = float(input("Enter daylight level (0 = dark, 10 = very sunny): "))
t = float(input("Enter current time (0–24 hours): "))

auto_light.input['daylight'] = d
auto_light.input['time'] = t

# Step 6: Compute output safely
try:
    auto_light.compute()
    bright_value = auto_light.output['brightness']
except:
    bright_value = 0

# Step 7: Output & Interpretation
print(f"\nDaylight Level: {d}/10, Time: {t} hrs")
print(f"Recommended Street Light Brightness: {bright_value:.2f}%")

if bright_value > 70:
    print("Action: Lights should be fully ON for visibility\n\n")
elif 40 <= bright_value <= 70:
    print("Action: Lights should be ON at medium brightness\n\n")
else:
    print("Action: Lights can remain DIM or OFF\n\n")

# Step 8: Visualization
plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'legend.fontsize': 10,
    'figure.figsize': (7, 5),
    'axes.grid': True,
    'grid.alpha': 0.3
})

daylight.view()
plt.title("Daylight Membership Functions")
plt.xlabel("Daylight Level")
plt.ylabel("Membership")

time.view()
plt.title("Time of Day Membership Functions")
plt.xlabel("Time (hours)")
plt.ylabel("Membership")

brightness.view(sim=auto_light)
plt.title("Brightness Membership Functions")
plt.xlabel("Brightness (%)")
plt.ylabel("Membership")

plt.suptitle("Fuzzy Control System for Automatic Street Light", fontsize=15, y=1.05)
plt.tight_layout()
plt.show()
