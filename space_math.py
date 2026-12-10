#Input
orbit_height=float(input("Enter Orbit Height in Meters: "))

#variables
r=orbit_height+6371000 #converts orbit height to orbital radius

#gravitational paremeters
earth_gp=(3.986004418*(pow(10, 14)))#calculates earth's GP

#Equations
def orbital_velocity():
    earth_gpr=(earth_gp/r) #first half of the orbital velocity equation
    v=pow(earth_gpr, 0.5) #second half of orbital velocity equation
    print("Estimated Orbital Velocity:", v, "m/s")

#Print
orbital_velocity()
