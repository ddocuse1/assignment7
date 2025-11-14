import matplotlib.pyplot as plt
import numpy as np

dt = 0.01 #s
Y = [2]
V = [0]
T = [0] #s
m = 2
k = 3
endtime = 20 #s
trange = int(endtime/dt)
blah = 6 #change value for new graph
c = np.sqrt(blah*k/m)

def y_ODE(v):
    return v

def V_ODE(v,y):
    return -c*v-(k/m)*y

def y_euler(y,v):
    k1 = dt * y_ODE(v)
    return y + k1

def V_euler(v,y):
    k1 = dt * V_ODE(v,y)
    return v + k1

for j in range(trange):
    V.append(V_euler(V[-1],Y[-1]))
    Y.append(y_euler(Y[-1],V[-1]))
    T.append(dt*(j+1))

Y = np.array(Y)
T = np.array(T)

Y_pos = np.ma.masked_where(Y < 0, Y)
Y_neg = np.ma.masked_where(Y >= 0, Y)

plt.plot(T, Y_pos, color='green', label='Positive')
plt.plot(T, Y_neg, color='red', label='Negative')

plt.xlabel('Time (s)')
plt.ylabel('Displacement (Y)')
plt.title(r'Damped Oscillator (C = $\sqrt{{{}k/m}}$)'.format(blah))
#plt.savefig(f'harmosc_c{round(c, 2)}.png') #uncomment to save figs
plt.show()