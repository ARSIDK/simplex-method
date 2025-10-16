import numpy as np
from scipy.optimize import linprog

def solve_simplex_manually():

    c = [-10, -4]  
    A = [
        [2, 1],   
        [3, 1],   
        [3, 2]   
    ]

    b = [6000, 7000, 10000]
    
    x_bounds = [(0, None), (0, None)]
    
    result = linprog(c, A_ub=A, b_ub=b, bounds=x_bounds, method='simplex')
    
    print(f"x1 (чулки) = {result.x[0]:.2f} пар")
    print(f"x2 (носки) = {result.x[1]:.2f} пар")
    print(f"Max = {-result.fun:.2f} руб./день")
    
    print(f"Участок 1: 0.02*{result.x[0]:.2f} + 0.01*{result.x[1]:.2f} = {0.02*result.x[0] + 0.01*result.x[1]:.2f}  ≤ 60 ч")
    print(f"Участок 2: 0.03*{result.x[0]:.2f} + 0.01*{result.x[1]:.2f} = {0.03*result.x[0] + 0.01*result.x[1]:.2f}  ≤ 70 ч")  
    print(f"Участок 3: 0.03*{result.x[0]:.2f} + 0.02*{result.x[1]:.2f} = {0.03*result.x[0] + 0.02*result.x[1]:.2f}  ≤ 100 ч")
    
    return result

def solve_minimization():
    print("МИНИМИЗАЦИЯ")
    
    c = [10, 4]  
    A = [
        [2, 1],
        [3, 1], 
        [3, 2]
    ]
    
    b = [6000, 7000, 10000]

    x_bounds = [(0, None), (0, None)]
    
    result_min = linprog(c, A_ub=A, b_ub=b, bounds=x_bounds, method='simplex')
    
    print(f"x1 = {result_min.x[0]:.2f} ")
    print(f"x2  = {result_min.x[1]:.2f} ") 
    print(f"Min = {result_min.fun:.2f}")

def print_problem_statement():

    print("Целевая функция: Z = 10*x1 + 4*x2 → max")
    print("Ограничения:")
    print("0.02*x1 + 0.01*x2 ≤ 60")
    print("0.03*x1 + 0.01*x2 ≤ 70") 
    print("0.03*x1 + 0.02*x2 ≤ 100")
    print("x1 ≥ 0, x2 ≥ 0")
    print("x1 - чулки")
    print("x2 - носки")
    print("=" * 50)

if __name__ == "__main__":
    print_problem_statement()
    
    result_max = solve_simplex_manually()
    resources_available = [60, 70, 100]