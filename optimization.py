from scipy.optimize import linprog

def main():
    # Objective function coefficients (cost)
    # Minimize: 50*x1 + 80*x2
    c = [50, 80]

    # Inequality constraints (A_ub * x <= b_ub)
    # Labor constraint: 5*x1 + 2*x2 <= 20
    # Output constraint: -10*x1 -12*x2 <= -90  (converted from >=)
    A_ub = [
        [5, 2],
        [-10, -12]
    ]

    b_ub = [20, -90]

    # Bounds for x1 and x2 (x >= 0)
    bounds = [(0, None), (0, None)]

    result = linprog(
        c,
        A_ub=A_ub,
        b_ub=b_ub,
        bounds=bounds,
        method="highs"
    )

    if result.success:
        x1, x2 = result.x
        print("Optimal solution found:")
        print(f"X1 hours: {x1:.2f}")
        print(f"X2 hours: {x2:.2f}")
        print(f"Minimum cost: ${result.fun:.2f}")
    else:
        print("No feasible solution found.")

if __name__ == "__main__":
    main()
