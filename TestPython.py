import matplotlib.pyplot as plt

def beam_bmd_plot():
    # Beam input
    L = float(input("Enter beam span L (m): "))

    # Load type
    load_type = input("Enter load type ('point' or 'udl'): ").lower()

    steps = 200
    x_values = [i*L/steps for i in range(steps+1)]
    M_values = []

    if load_type == 'point':
        P = float(input("Enter point load P (kN): "))
        x_from_right = float(input("Enter distance from RIGHT support (m): "))
        if x_from_right > L:
            print("Error: Load position cannot be greater than span length.")
            return

        a = L - x_from_right
        RA = (P * x_from_right) / L
        RB = (P * a) / L
        M_max = RA * a

        print("\nPoint Load Results:")
        print("RA =", round(RA,3), "kN")
        print("RB =", round(RB,3), "kN")
        print("Maximum Moment =", round(M_max,3), "kN.m")

        for s in x_values:
            if s < a:
                M = RA * s
            else:
                M = RA * s - P * (s - a)
            M_values.append(M)

    elif load_type == 'udl':
        w = float(input("Enter uniform load w (kN/m): "))
        RA = RB = w * L / 2
        M_max = w * L**2 / 8

        print("\nUDL Results:")
        print("RA =", round(RA,3), "kN")
        print("RB =", round(RB,3), "kN")
        print("Maximum Moment =", round(M_max,3), "kN.m")

        for s in x_values:
            M = RA * s - (w * s**2)/2
            M_values.append(M)

    else:
        print("Invalid load type!")
        return

    # Plot Bending Moment Diagram
    plt.figure()
    plt.plot(x_values, M_values, color='red', linewidth=2)
    plt.fill_between(x_values, 0, M_values, color='pink', alpha=0.4)
    plt.xlabel("Beam Length (m)")
    plt.ylabel("Bending Moment (kN.m)")
    plt.title("Bending Moment Diagram")
    plt.axhline(0, color='black')
    plt.grid(True)
    plt.show()

# Run
beam_bmd_plot()