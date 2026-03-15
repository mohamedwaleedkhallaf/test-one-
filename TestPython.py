import matplotlib.pyplot as plt

def beam_solver():

    print("\n--- Simple Beam Solver ---")

    # Beam span
    L = float(input("Enter beam span L (m): "))

    # Load type
    load_type = input("Enter load type ('point' or 'udl'): ").lower()

    steps = 400
    x_values = [i * L / steps for i in range(steps + 1)]

    M_values = []
    V_values = []

    if load_type == "point":

        P = float(input("Enter point load P (kN): "))
        x_from_right = float(input("Enter distance from RIGHT support (m): "))

        if x_from_right > L:
            print("Error: load position cannot be greater than span.")
            return

        a = L - x_from_right

        # Reactions
        RA = (P * x_from_right) / L
        RB = (P * a) / L

        print("\nResults")
        print("RA =", round(RA,3), "kN")
        print("RB =", round(RB,3), "kN")

        for x in x_values:

            if x < a:
                V = RA
                M = RA * x
            else:
                V = RA - P
                M = RA * x - P * (x - a)

            V_values.append(V)
            M_values.append(M)

        print("Maximum Moment =", round(max(M_values),3), "kN.m")
        print("Moment occurs at x =", round(a,3), "m")

    elif load_type == "udl":

        w = float(input("Enter UDL load w (kN/m): "))

        RA = RB = w * L / 2

        print("\nResults")
        print("RA =", round(RA,3), "kN")
        print("RB =", round(RB,3), "kN")

        for x in x_values:

            V = RA - w * x
            M = RA * x - (w * x**2) / 2

            V_values.append(V)
            M_values.append(M)

        print("Maximum Moment =", round(max(M_values),3), "kN.m")
        print("Maximum occurs at midspan =", L/2, "m")

    else:
        print("Invalid load type")
        return

    # -------- SHEAR FORCE DIAGRAM --------

    plt.figure()
    plt.plot(x_values, V_values)
    plt.fill_between(x_values, 0, V_values, alpha=0.3)
    plt.axhline(0)
    plt.title("Shear Force Diagram")
    plt.xlabel("Beam Length (m)")
    plt.ylabel("Shear Force (kN)")
    plt.grid(True)

    # -------- BENDING MOMENT DIAGRAM --------

    plt.figure()
    plt.plot(x_values, M_values)
    plt.fill_between(x_values, 0, M_values, alpha=0.3)
    plt.axhline(0)
    plt.title("Bending Moment Diagram")
    plt.xlabel("Beam Length (m)")
    plt.ylabel("Moment (kN.m)")
    plt.grid(True)

    plt.show()


beam_solver()
print("gabry")

