#Input
Orbit_Height=500000

#variables
r=Orbit_Height+6371000

#gravitational paremeters
earth_gp=(3.986004418*(pow(10, 14)))
earth_gpr=(earth_gp/r)

#Equations
def Orbital_Velocity():
    v=pow(earth_gpr, 0.5)
    print("Estimated Orbital Velocity:", v, "m/s")

#Print
Orbital_Velocity()
