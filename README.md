This repository contains a simple Python script that demonstrates how to solve a linear programming problem using scipy.optimize.linprog.

The goal is to minimize a cost function based on two decision variables, subject to labor and production constraints. The script defines the objective coefficients, inequality constraints, variable bounds, and then solves the problem using the HiGHS method.

If a feasible solution exists, the program prints the optimal values for each variable and the minimum cost. If not, it reports that no feasible solution was found.

Requirements:

Python 3
scipy

Run the script directly to see the optimization result.
