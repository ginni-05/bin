import numpy as np
import math

# Gaussian membership function
def gauss_mf(x, c, sigma):
    return math.exp(-0.5 * ((x - c) / sigma)**2)

# ----------------------------
# Input MFs (easy, fixed values)
# ----------------------------

def temp_mf(t):
    return {
        "cold": gauss_mf(t, 10, 5),
        "warm": gauss_mf(t, 25, 5),
        "hot":  gauss_mf(t, 38, 5)
    }

def hum_mf(h):
    return {
        "low": gauss_mf(h, 20, 10),
        "med": gauss_mf(h, 50, 10),
        "high": gauss_mf(h, 80, 10)
    }

def co2_mf(c):
    return {
        "low": gauss_mf(c, 300, 40),
        "med": gauss_mf(c, 500, 60),
        "high": gauss_mf(c, 800, 60)
    }

def pm25_mf(p):
    return {
        "low": gauss_mf(p, 10, 10),
        "med": gauss_mf(p, 60, 20),
        "high": gauss_mf(p, 150, 30)
    }

# ----------------------------
# Fuzzy rules (simple ANFIS)
# Each rule has a linear output (Sugeno)
# ----------------------------

rules = [
    ("hot", "low",  "high", "high", lambda t,h,c,p: 180),     # Very bad AQI
    ("warm","med",  "med",  "med",  lambda t,h,c,p: 120),
    ("cold","high", "low",  "low",  lambda t,h,c,p: 50),      # Good AQI
    ("hot","high",  "high", "high", lambda t,h,c,p: 200),
    ("warm","low",  "med",  "high", lambda t,h,c,p: 150)
]

# ----------------------------
# ANFIS Inference (Weighted avg)
# ----------------------------

def anfis_predict(temp, hum, co2, pm25):
    mf_t = temp_mf(temp)
    mf_h = hum_mf(hum)
    mf_c = co2_mf(co2)
    mf_p = pm25_mf(pm25)

    total_w = 0
    total_output = 0

    for r in rules:
        t_f, h_f, c_f, p_f, func = r

        # firing strength: AND of all membership degrees
        w = mf_t[t_f] * mf_h[h_f] * mf_c[c_f] * mf_p[p_f]

        # Sugeno consequent output
        out = func(temp, hum, co2, pm25)

        total_w += w
        total_output += w * out

    if total_w == 0:
        return 0

    return total_output / total_w

# ----------------------------
# USER INPUT
# ----------------------------

temp = float(input("Enter Temperature (°C): "))
hum = float(input("Enter Humidity (%): "))
co2 = float(input("Enter CO₂ level (ppm): "))
pm25 = float(input("Enter PM2.5 level (µg/m³): "))

aqi = anfis_predict(temp, hum, co2, pm25)
print("\nPredicted AQI =", round(aqi, 2))

# Interpretation
if aqi < 50:
    print("Air Quality: GOOD")
elif aqi < 100:
    print("Air Quality: MODERATE")
elif aqi < 150:
    print("Air Quality: UNHEALTHY FOR SENSITIVE GROUPS")
elif aqi < 200:
    print("Air Quality: UNHEALTHY")
else:
    print("Air Quality: VERY UNHEALTHY/HAZARDOUS")
