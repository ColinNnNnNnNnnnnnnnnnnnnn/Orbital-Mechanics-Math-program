from math import sqrt
operation = input("Choose Circular Orbit (C) or Elliptical Orbit (E): ").strip().lower()

#global variables
orbit_height=float(input("Enter Current Orbit Height in Meters: "))
r=orbit_height+6371000
earth_gp=(3.986004418*(pow(10, 14)))

def orbital_period():
    t=2*3.141592653589793*pow(r, 1.5)/pow(earth_gp, 0.5)
    print("Estimated Orbital Period:", round(t/60, 3), "minutes")

def orbital_velocity(): #orbital velocity for a circular orbit
    earth_gpr=(earth_gp/r) #first half of the orbital velocity equation
    v=pow(earth_gpr, 0.5) #second half of orbital velocity equation
    print("Estimated Orbital Velocity:", round(v, 3), "m/s")

if operation == "c":
    orbital_velocity()
    orbital_period()

elif operation == "e":
    apoapsis=float(input("Enter Apopapsis in Meters: "))
    periapsis=float(input("Enter Periapsis in Meters: "))
    apoapsis_r=apoapsis+6371000
    periapsis_r=periapsis+6371000
    semi_major_axis=(apoapsis_r+periapsis_r)/2
    v=sqrt(earth_gp*((2/r)-(1/semi_major_axis)))
    print("Estimated Orbital Velocity:", round(v, 3), "m/s")
                        


