def orbital_velocity():
    r=orbit_height+6371000
    earth_gp=(3.986004418*(pow(10, 14)))
    earth_gpr=(earth_gp/r) #first half of the orbital velocity equation
    v=pow(earth_gpr, 0.5) #second half of orbital velocity equation
    print("Estimated Orbital Velocity:", round(v, 3), "m/s")

operation = input("Choose Circular Orbit (C): ").strip().lower()

if operation == "c":
    orbit_height=float(input("Enter Orbit Height in Meters: "))
    orbital_velocity()



