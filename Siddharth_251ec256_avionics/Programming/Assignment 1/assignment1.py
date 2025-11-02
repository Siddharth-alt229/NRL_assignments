import matplotlib.pyplot as plt
import random

x = 0
x_data = []
temp_data = []
volt_data = []
current_data = []
fig, (ax_1, ax_2, ax_3) = plt.subplots(1, 3)
ax_1.set_xlim(0, 300)
ax_1.set_ylim(0, 200)
ax_2.set_xlim(0, 300);
ax_2.set_ylim(0, 30)
ax_3.set_xlim(0, 300)
ax_3.set_ylim(0, 5)
graph_1 = ax_1.plot([], [])
graph_2 = ax_2.plot([], [])
graph_3 = ax_3.plot([], [])
plt.suptitle("Temperature, voltage and current data w.r.t time")
ax_1.set_title("Temperature v/s time")
ax_2.set_title("Voltage v/s time")
ax_3.set_title("Current v/s time")
ax_1.set_xlabel("Time")
ax_1.set_ylabel("Temperature")
ax_2.set_xlabel("Time")
ax_2.set_ylabel("Voltage")
ax_3.set_xlabel("Time")
ax_3.set_ylabel("Current")
while x<250:
	temp_data.append(random.uniform(0, 150))
	volt_data.append(random.uniform(0, 25))
	current_data.append(random.uniform(0, 5))
	x_data.append(x)
	x+=1
	graph_1[0].set_data(x_data, temp_data)
	graph_2[0].set_data(x_data, volt_data)
	graph_3[0].set_data(x_data, current_data)
	fig.canvas.draw()
	plt.pause(0.05)

plt.show()