import matplotlib.pyplot as plt

m = 2000
thrust_initial = 50*1000
acc_upto_10 = (thrust_initial-m*9.8)/m
acc_then = -9.8
altitude = []
velocity = []
time = []
final_launch_velocity = acc_upto_10*10
maxi_alt_time = (final_launch_velocity/9.8)+10
maxi_alt = (final_launch_velocity*(maxi_alt_time-10)-0.5*9.8*((maxi_alt_time-10)**2))+0.5*acc_upto_10*10*10
fig, (ax_1, ax_2) = plt.subplots(1, 2)
ax_1.set_ylim(0, 5000)
ax_2.set_ylim(0, 300)
ax_1.set_xlabel("Time")
ax_2.set_xlabel("Time")
ax_1.set_ylabel("Altitude")
ax_2.set_ylabel("Velocity")
graph_alt = ax_1.plot(time, altitude, color="green")
graph_vel = ax_2.plot(time, velocity, color="blue")

for t in range(1550):
	if(t<10):
		altitude.append(0.5*acc_upto_10*t*t)
		velocity.append(acc_upto_10*t)
	else:
		altitude.append((final_launch_velocity*(t-10)-0.5*9.8*((t-10)**2))+0.5*acc_upto_10*10*10)
		velocity.append(final_launch_velocity-9.8*(t-10))
	if(t and altitude[-1] < 0):
		break;
	time.append(t)
	if(t == int(maxi_alt_time)):
		ax_1.scatter(maxi_alt_time, altitude[t], color="red")
	if(velocity[-1]==final_launch_velocity):
		ax_2.scatter(t, final_launch_velocity, color="red")
	ax_1.set_xlim(0, t)
	ax_2.set_xlim(0, t)
	graph_alt[0].set_data(time, altitude)
	graph_vel[0].set_data(time, velocity)
	fig.canvas.draw()
	plt.pause(0.05)

plt.show()
#f=g*(t-10)