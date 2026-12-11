N# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 19:53:01 2026

@author: bryba
"""

from matplotlib import pyplot as pp
import numpy as np


m = 2.0
k = 3.0

# Choose ONE damping coefficient per run

#c = 0.0               #(No damping)
#c = np.sqrt(6.0)     #(Critical damping)
#c = 1.0              #(Underdamped)
c = 3.0              #(Overdamped)



def myode(y):
    return -10*y


def euler(y, v, h):
    dydt, dvdt = derivatives(y, v)
    ynext = y + h*dydt
    vnext = v + h*dvdt

    return ynext, vnext


def derivatives(y, v):
    dydt = v
    dvdt = -(c/m)*v - (k/m)*y
    return dydt, dvdt



tmin = 0.0
tmax = 20.0
h = 0.01

t = np.arange(tmin, tmax+h, h)


y0 = 2.0
v0 = 0.0

y = [y0]
v = [v0]


for i in range(1, len(t)):
    ynext, vnext = euler(y[-1], v[-1], h)
    y.append(ynext)
    v.append(vnext)


pp.figure(figsize=(8,5))
pp.plot(t, y, linewidth=2)

pp.xlabel('Time (s)')
pp.ylabel('Displacement y(t)')
pp.grid(True)

pp.savefig('harmonic.png')
pp.show()

#breakpoint()