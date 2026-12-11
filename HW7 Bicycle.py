# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 19:26:00 2026

@author: bryba
"""

import numpy as np
import matplotlib.pyplot as pp

# Parameters
v0 = 4.0      # Initial velocity (m/s)
m = 70.0      # Mass of cyclist + bike (kg)
P = 400.0     # Power (Watts)
dt = 0.1      # Time step (s)
t_max = 200.0 # End time (s)

t = np.arange(0, t_max + dt, dt)
v = np.zeros(len(t))
v[0] = v0

# Euler method loop
for i in range(len(t) - 1):
    dvdt = P / (m * v[i])
    v[i + 1] = v[i] + dvdt * dt

# Plot results
pp.figure(figsize=(8, 5))
pp.plot(t, v, color='darkgreen', linewidth=2, label='No Air Drag')
pp.title('Cyclist Velocity Without Air Drag (P = 400 W, m = 70 kg)')
pp.xlabel('Time (s)')
pp.ylabel('Velocity (m/s)')
pp.legend()
pp.grid(True)
pp.tight_layout()
pp.savefig('bicycle_nodrag.png', dpi=300)
pp.show()
