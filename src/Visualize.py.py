import numpy as np
import matplotlib.pyplot as plt
from Beam import guassianbeam

wavelength = 632.8e-9  # Wavelength in meters (e.g., red light)
waist = 1e-3          # Beam waist in meters (e.g., 1 mm)
beam = guassianbeam(waist, wavelength)

z = np.linspace(0, 0.1, 500)  # Propagation distance from 0 to 0.1 meters
w_z = beam.w(z)

plt.figure(figsize=(6,4))
plt.plot(z, w_z*1000)  # convert to mm for easier reading
plt.xlabel('Propagation distance z [m]')
plt.ylabel('Beam radius w(z) [mm]')
plt.title('Gaussian Beam Radius vs Distance')
plt.grid(True)
plt.show()

z_plot = 0.02  # visualize at 2 cm from waist
x = np.linspace(-0.003, 0.003, 500) 
y = np.linspace(-0.003, 0.003, 500)
X, Y = np.meshgrid(x, y)
R = np.sqrt(X**2 + Y**2)
I = beam.intensity(R, z_plot)

plt.figure(figsize=(6,5))
plt.imshow(I, extent=[x.min()*1000, x.max()*1000, y.min()*1000, y.max()*1000],
           origin='lower', cmap='inferno')
plt.colorbar(label='Normalized Intensity')
plt.xlabel('x [mm]')
plt.ylabel('y [mm]')
plt.title(f'Gaussian Beam Intensity at z = {z_plot*100} cm')
plt.show()