import math
import time

start_time = time.time()
R = 6400 * (10**3)
h = 6800 * (10**3)
G = 6.674 * (10**(-11))
M_earth = 6*(10**24)
v = math.sqrt(G*M_earth/h)
x = 0
y = 0
m_tan = 0
gnd_stn_1 = (4525483.4, 4525483.4)
gnd_stn_2 = (0, 6400000)

start_time = time.time()
handler = ""
transfer = 0
for i in range(1, 1550):
	now_handler = ""
	x = h*math.cos(v*i/h)
	y = h*math.sin(v*i/h)
	m_tan = (-x/y)
	m_dist_line_gnd_1_y = (y-gnd_stn_1[1])
	m_dist_line_gnd_1_x = (x-gnd_stn_1[0])
	m_dist_line_gnd_2_y = (y-gnd_stn_2[1])
	m_dist_line_gnd_2_x = (x-gnd_stn_2[0])
	mag_los_gnd_1 = math.sqrt(m_dist_line_gnd_1_x**2+m_dist_line_gnd_1_y**2)
	mag_los_gnd_2 = math.sqrt(m_dist_line_gnd_2_x**2+m_dist_line_gnd_2_y**2)
	angle_1_gam = math.acos((gnd_stn_1[0]*m_dist_line_gnd_1_x+gnd_stn_1[1]*m_dist_line_gnd_1_y)/(R*mag_los_gnd_1))*180/3.1415
	angle_2_gam = math.acos((gnd_stn_2[0]*m_dist_line_gnd_2_x+gnd_stn_2[1]*m_dist_line_gnd_2_y)/(R*mag_los_gnd_2))*180/3.1415
	elev_1 = 90 - angle_1_gam
	elev_2 = 90 - angle_2_gam
	if(elev_1>0 and elev_2<0):
		now_handler = "g1"
	elif(elev_1<0 and elev_2>0):
		now_handler = "g2"
	elif(elev_1>0 and elev_2>0):
		if(mag_los_gnd_1>=mag_los_gnd_2):
			now_handler = "g2"
		else:
			now_handler = "g1"
	else:
		now_handler = ""
	if now_handler != handler:
		transfer = i-1
	handler = now_handler
	if(transfer):
		break

print(transfer)