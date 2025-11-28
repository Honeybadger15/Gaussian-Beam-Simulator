import numpy as np
class guassianbeam:
    def __init__(self, waist, wavelength):
        self.waist = waist
        self.wavelength = wavelength
        self.zR = np.pi * waist**2 /wavelength # Rayleigh range

    def w(self,z):
        return self.waist * np.sqrt(1 + (z/self.zR)**2) # Beam radius at distance z

    def R(self,z):
        if z == 0:
            return np.inf
        return z * (1 + (self.zR/z)**2) # Radius of curvature at distance z

    def gouy_phase(self,z):
        return np.arctan(z/self.zR) # Gouy phase at distance z
    
    def intensity(self,r,z):
        w_z = self.w(z)
        return (2/(np.pi * w_z**2)) * np.exp(-2 * r**2 / w_z**2) # Intensity at radius r and distance z
