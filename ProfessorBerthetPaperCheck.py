# This code is to check my code gets the same results as Professor Berthet's "Analytical modelling of an aerobraking orbit" (2026) for the N-sat orbit, 140 x 30,000 km

import math
import numpy as np

GM = 3.986e14
R = 6371000.0
rp = R + 140000 # r at periapsis
ra = R + 30000000 # r at apoapsis
x = rp
y = 0
e = (ra - rp)/(ra + rp) # eccentricity

r = (x**2 + y**2)**0.5
ax = -1 * x/r * (GM / r**2)
ay = -1 * y/r * (GM / r**2)

v = (GM/r)**0.5 * (1 + e)**0.5
vx = -1 * y/r * v
vy = x/r * v

distance_list = []
heating_list = []
dt = 0.1

#BERTHET'S VALUES
h_data = [100000, 110000, 120000, 130000, 140000, 150000, 180000, 200000, 250000, 300000, 350000, 400000, 450000, 500000, 600000, 700000, 800000, 900000, 1000000]
density_data = [5.64e-7, 8.47e-8, 1.87e-8, 6.93e-9, 3.43e-9, 1.97e-9, 5.75e-10, 3.05e-10, 8.38e-11, 2.87e-11, 1.12e-11, 4.75e-12, 2.14e-12, 1e-12, 2.47e-13, 6.92e-14, 2.26e-14, 8.93e-15, 4.37e-15]

CB = 16.8 # Berthet's value for the ballistic coefficient of the spacecraft in kg/m^2
dv = 0

a = (ra + rp)/2 # semi-major axis of the orbit in meters
T = 2*math.pi*(a**3/GM)**0.5 # orbital period in seconds

for i in range(int((T/dt)/2)): #simulate for one half orbit
    x += vx * dt
    y += vy * dt
    r = (x**2 + y**2)**0.5
    ax = -1 * x/r * (GM / r**2)
    ay = -1 * y/r * (GM / r**2)
    h = r - R   #distance from the surface of the Earth in meters
   
    density = 10**np.interp(h, (h_data), np.log10(density_data)) #density in kg/m^3
   # Berthet uses (q = 0.5 * rho * V^3) so Ch = 1
    V = (vx**2 + vy**2)**0.5
    q = (0.5 * density * V**3)
    accel = (0.5 * density * V**2) * (1/CB)
    dv += accel * dt
    ax_drag = -1 * vx/V * accel
    ay_drag = -1 * vy/V * accel
    vx += (ax+ax_drag) * dt
    vy += (ay+ay_drag) * dt
    distance_list.append(r)
    heating_list.append(q)

print (f"starting velocity: {v:.0f} m/s (paper: 10191)")
print (f"Change in velocity: {2*dv:.2f} m/s (paper: 1.53)") # *2 due to only simulating half an orbit
print (f"Peak heating: {max(heating_list):.0f} W/m^2 (paper: 1814)")