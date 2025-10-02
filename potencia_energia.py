from sage.all import *

# Variables y supuestos
var('t T A omega0 theta a', domain='real')
assume(a > 0, a, 'real', omega0 > 0, omega0, 'real', theta, 'real', A, 'real', T > 0)

# Escalón "robusto" para construir señales si te hace falta:
def u(x): return (sign(x) + 1)/2   # u(0)=1/2 (no afecta integrales)

def _abs2(expr): return conjugate(expr)*expr

def _sum_integrals_over_splits(integrand, var, splits):
    # integra en tramos: (-∞, s1), (s1, s2), ..., (sN, ∞)
    pts = [-oo] + list(splits) + [oo]
    total = 0
    for a_, b_ in zip(pts, pts[1:]):
        try:
            total += integrate(integrand, (var, a_, b_))
        except Exception:
            # si un tramo diverge, marcamos ∞
            return oo
    return total

def calcular_energia(x_t, t, splits=(0,)):
    integrando = _abs2(x_t)
    # intenta integral completa
    try:
        E = integrate(integrando, (t, -oo, oo))
        # si quedó sin evaluar, partimos en tramos
        if 'integrate(' in repr(E):
            raise RuntimeError('unevaluated')
        return E
    except Exception:
        return _sum_integrals_over_splits(integrando, t, splits)

def calcular_potencia(x_t, t, T0=None, splits=(0,)):
    integrando = _abs2(x_t)
    if T0 is not None:
        return integrate(integrando, (t, 0, T0)) / T0
    # promedio en [-T/2, 0] y [0, T/2]
    I_left  = integrate(integrando, (t, -T/2, 0))
    I_right = integrate(integrando, (t, 0,  T/2))
    return limit((I_left + I_right)/T, T=oo)

def tidy(expr):
    # Intenta una simplificación simbólica más agresiva y canónica
    try:
        return maxima(expr).radcan().sage()
    except Exception:
        try:
            return expr.simplify_full()
        except Exception:
            return expr

def fmt(expr):
    # No intentes simplificar infinitos
    return expr if expr in (oo, -oo) else tidy(expr)

# ====== Pruebas ======
x_energy = A*exp(-a*t**2)       # e^{-a |t|} u(t)
print('Energía:', fmt(calcular_energia(x_energy, t)))    # 1/(2*a)
print('Potencia:', fmt(calcular_potencia(x_energy, t)))  # 0