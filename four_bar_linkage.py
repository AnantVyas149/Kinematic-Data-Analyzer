import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv(r"C:\Users\VICTUS\Desktop\four_bar_kinematics.csv")
t = df['Time_s'].values

### velocity x and y

df['Vx_mm_s'] = np.gradient(df['X_mm'],t)
df['Vy_mm_s'] = np.gradient(df['Y_mm'],t)

### acceleration 
df['Ax_mm_s2'] = np.gradient(df['Vx_mm_s'],t)
df['Ay_mm_s2'] = np.gradient(df['Vy_mm_s'],t)

### angular velocity and crankangle
df['CrankAngle_radian'] = np.radians(df['CrankAngle_deg'])
df['AngularVelocity'] = np.gradient(df['CrankAngle_radian'],t)

# df.to_csv(r'D:\Python\project_1(Four_Bar_Linkage)',index=False)

# plt.style.use('dark_background')

fig ,axs = plt.subplots(3,1,figsize=(10,8),sharex = True)

### ploting Y  position

axs[0].plot(df['Time_s'],df['Y_mm'],color = 'cyan',linewidth =2)
axs[0].set_ylabel('Position Y (mm)')
axs[0].set_title('Vertical Kinematic Profiles of the Mechanism')
axs[0].grid(True,alpha = 0.3)

### plot Y velocity
axs[1].plot(df['Time_s'],df['Vy_mm_s'],color = 'magenta',linewidth =2)
axs[1].set_ylabel('Velocity Y (mm/s)')
axs[1].grid(True,alpha=0.3)

### plot Y acceleration
axs[2].plot(df['Time_s'],df['Ay_mm_s2'],color = 'yellow',linewidth =2)
axs[2].set_ylabel('Acceleration Y (mm/s2)')
axs[2].set_xlabel('Time (s)')
axs[2].grid(True,alpha=0.3)

plt.tight_layout
plt.show()

### phase potrait
### velocity vs position
plt.figure(figsize=(8,6))
sns.scatterplot(x='Y_mm',y='Vy_mm_s',data=df,hue='Time_s',palette='viridis',legend=False)
plt.title('Phase Portrait: Velocity vs. Position')
plt.xlabel('Position Y (mm)')
plt.ylabel('Velocity Y (mm/s)')
plt.grid(True, alpha=0.3)
plt.show()

### variable corelation materix
sns.pairplot(df[['Y_mm','Vy_mm_s','Ay_mm_s2']])
plt.show()


