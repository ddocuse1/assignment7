#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 11 11:45:29 2025

@author: dustindocusen
"""

import creategrid as cg
import matplotlib.pyplot as pp
import numpy as np


k = 8.987e9
nParticles = 50
data = cg.qgrid(nParticles)

#Potential Calculations
x = np.arange(-11,11.1,0.1)
y = np.arange(-21,21.1,0.1)
X, Y = np.meshgrid(x, y)
V = []

for j in range(len(data['charges'])):
    dx = X - data['coordinates'][j][0]
    dy = Y - data['coordinates'][j][1]
    r = np.sqrt(dx**2 + dy**2)
    r[r == 0] = np.nan
    V.append(k*data['charges'][j]/r)

total_V = np.zeros_like(V[0])
for j in range(len(V)):
    total_V = total_V + V[j]
    
mask = np.abs(total_V) > 1e12
Vmasked = np.ma.masked_where(mask, total_V)

#Electric Field Calculations
xE = np.arange(-11, 11, 0.88)
yE = np.arange(-21,21, 0.88)
XE, YE = np.meshgrid(xE,yE)
Ex = []
Ey = []

for j in range(nParticles):
    DX = XE - data['coordinates'][j][0]
    DY = YE - data['coordinates'][j][1]
    R = np.sqrt(DX**2 + DY**2)
    R[R == 0] = np.nan
    Ex.append(-k*data['charges'][j]*DX*R**(-3))
    Ey.append(-k*data['charges'][j]*DY*R**(-3))

total_Ex = np.zeros_like(Ex[0])
total_Ey = np.zeros_like(Ey[0])
for j in range(len(Ex)):
    total_Ex = total_Ex + Ex[j]
    total_Ey = total_Ey + Ey[j]

E = np.sqrt(total_Ex**2 + total_Ey**2)

Emax = np.percentile(E, 90)  
mask = E > Emax
total_Ex[mask] = np.nan
total_Ey[mask] = np.nan

# Mask arrows too close to charges
for j in range(nParticles):
    close = ( (XE - data['coordinates'][j][0])**2
            + (YE - data['coordinates'][j][1])**2 ) < (0.5**2)   # radius = 0.5
    total_Ex[close] = np.nan
    total_Ey[close] = np.nan

pp.title("Electric Potential and Electric Field", fontsize=14)
pp.xlabel("X (m)", fontsize=12)
pp.ylabel("Y (m)", fontsize=12)




cf = pp.contourf(X, Y, Vmasked, levels=100, cmap='RdBu')
q = pp.quiver(XE, YE, total_Ex, total_Ey, scale=1.5e11, color='black')
pp.quiverkey(q,0.9, -0.1,1e10, r'$|\vec{E}| = 10^{10}\ \mathrm{V/m}$',labelpos='W')
pp.colorbar(cf, label="Electric Potential (V)")
#pp.savefig('potentialHW7.png') #uncomment to save figs
pp.show()
