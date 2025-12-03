import matplotlib.pyplot as plt

g = 9.81 #m/s^2
dt = 0.1 #s
p = 400 #W
m = 70 #kg
V = [4] #m/s
T = [0] #s
endtime = 200 #s
trange = int(200/dt)

#Define dv/dt
def myODE(v):
    return p/(m*v)

#Second order Runge-kutta estimation
def rk2step(vn):
    k1 = dt * myODE(vn)
    k2 = dt * myODE(vn + k1/2)
    return vn + k2

#Iterate over time range
for j in range(trange):
    V.append(rk2step(V[-1]))
    T.append(dt*(j+1))
    
#Plot results
plt.plot(T,V)
plt.title('Velocity vs Time')
plt.xlabel('Time (s)')
plt.ylabel('Velocity (m/s)')
plt.show()
#plt.savefig('bicycle.png') #uncomment to save figs
