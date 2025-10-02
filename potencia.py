import sympy as sp

# Define variables y calcula la potencia (igual que en tu código)
t, T, a = sp.symbols('t T a', real=True, positive=True)
x_t = sp.exp(-a * sp.Abs(t))
integral_result = 2 * sp.integrate(sp.Abs(x_t)**2, (t, 0, T/2))
power = sp.limit((1/T) * integral_result, T, sp.oo)

# Usa la función latex() para obtener la representación en LaTeX
latex_power = sp.latex(power)
print(f'Código LaTeX para el resultado: ${latex_power}$')