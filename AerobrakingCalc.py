# This calculator calculates aerobraking using drag and heating from my collected SPARTA values and Professor Berthet's density values.

import matplotlib.pyplot as plt
import math
import numpy as np

Starting_Height = 120000 #starting height of spacecraft in meters
Orbit_time = 40000 #simulate for num of orbits, 8000 being just over 1 orbit

GM = 3.986e14  # earth's gravitational constant in m^3/s^2
R = 6371000.0 # earth radius in meters
m = 100 # mass of spacecraft in kg
x = R + Starting_Height # the x position of the spacecraft in meters
y = 0 # the y position of the spacecraft in meters
L = 2 # length of spacecraft in meters
A = 2 # cross-sectional area of spacecraft in m^2

r = (x**2 + y**2)**0.5
ax = -1 * x/r * (GM / r**2)
ay = -1 * y/r * (GM / r**2)

v = (GM/r)**0.5 * 1.1 # initial velocity of spacecraft in m/s, 1.1 times the circular orbit velocity for a stretched orbit
vx = -1 * y/r * v
vy = x/r * v

xs = []
ys = []
distance_list = []
heating_list = []
Kn_list = []
dt = 1

Kn_data = [0.1, 0.42, 1.25,10,1000] # Values from my own SPARTA runs with 1000 standing for the collisionless run
Ch_data = [0.4068, 0.6810, 0.8196, 0.9417, 1.0]
Cd_data = [1.8369, 1.994, 2.0296, 2.0625, 2.146]

#PROFESSOR BERTHET'S VALUES "Analytical modelling of an aerobraking orbit" (2026), Table A.2. Height in meters and density in kg/m^3
h_data = [100000, 110000, 120000, 130000, 140000, 150000, 180000, 200000, 250000, 300000, 350000, 400000, 450000, 500000, 600000, 700000, 800000, 900000, 1000000]
density_data = [5.64e-7, 8.47e-8, 1.87e-8, 6.93e-9, 3.43e-9, 1.97e-9, 5.75e-10, 3.05e-10, 8.38e-11, 2.87e-11, 1.12e-11, 4.75e-12, 2.14e-12, 1e-12, 2.47e-13, 6.92e-14, 2.26e-14, 8.93e-15, 4.37e-15]
for i in range(Orbit_time): #simulate for num of orbits, 8000 being just over 1 orbit
    x += vx * dt
    y += vy * dt
    r = (x**2 + y**2)**0.5
    ax = -1 * x/r * (GM / r**2)
    ay = -1 * y/r * (GM / r**2)
    h = r - R   #distance from the surface of the Earth in meters
    if h < 80000:
     print ("Crashed.")     #80000 is too low to survive, so if the spacecraft goes below this height, it is considered to have crashed.
     break
    density = 10**np.interp(h, (h_data), np.log10(density_data))# density in kg/m^3
    n = density/2.4875e-26      # molecular number density in m^-3 with 2.4875e-26 being the mass of a single air molecule in kg
    mean_free_path = 1/(2**0.5*math.pi*3e-10**2*n)  #mean free path in meters with 3e-10 being the diameter of an air molecule in meters
    Kn = mean_free_path/L   # average distance between collisions divided by the length of the object
    Ch = np.interp(np.log10(Kn), np.log10(Kn_data), Ch_data)   #heating coefficient interpolated from SPARTA runs
    Cd = np.interp(np.log10(Kn), np.log10(Kn_data), Cd_data)   #drag coefficient interpolated from SPARTA runs
    V = (vx**2 + vy**2)**0.5
    drag = Cd * (0.5 * density * V**2 * A)
    q = Ch * (0.5 * density * V**3)
    accel = drag/m
    ax_drag = -1 * vx/V * accel # acceleration due to drag in the x direction
    ay_drag = -1 * vy/V * accel # acceleration due to drag in the y direction
    vx += (ax+ax_drag) * dt
    vy += (ay+ay_drag) * dt
    xs.append(x)
    ys.append(y)
    distance_list.append(r)
    heating_list.append(q)
    Kn_list.append(Kn)
T_max = ((max(heating_list)/(0.9*5.67e-8))**0.25)-273.15 # Maximum temperature in Celsius, with 0.9 being the emissivity of the spacecraft and 5.67e-8 being the Stefan-Boltzmann constant in W/m^2/K^4
print (f"Maximum temperature: {T_max:.2f} °C")
print (f"Knudsen number: {min(Kn_list):.2f}")
print (f"Peak heating: {max(heating_list):.1f} W/m^2")

laps = 0
peaks = []
for i in range(1, len(distance_list)-1):
    if distance_list[i] > distance_list[i-1] and distance_list[i] > distance_list[i+1]:
        peaks.append((distance_list[i]-R)/1000)
        if peaks[-1] > 1000:
            laps += 1

max_r = (max(distance_list) - R)/1000
min_r = (min(distance_list) - R)/1000

heights = [(r - R)/1000 for r in distance_list]

if len(peaks) >= 5:
    drop = (peaks[0] - peaks[4])/4
    print (f"Drop per lap: {drop:.1f} km")

plt.plot(heights)
plt.xlabel('Time (s)')
plt.ylabel('Height (km)')
plt.title('Orbit Simulation')
plt.savefig('orbit.png')

print (f"Highest Point: {max_r:.1f} km")
print (f"Lowest Point: {min_r:.1f} km")