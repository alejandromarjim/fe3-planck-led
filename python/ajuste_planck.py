# Constante de Planck con LED: ajuste de V0 frente a 1/lambda
# Version en Python de ajuste_planck.m
# Necesita: numpy, scipy, matplotlib
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Datos de ejemplo (sustituir por los propios)
lam = np.array([940, 630, 590, 525, 470, 400]) * 1e-9  # m
V0 = np.array([1.17, 1.82, 1.95, 2.21, 2.49, 2.95])     # V

# Ajuste lineal: V0 = m*(1/lambda) + b
x = 1 / lam
aj = linregress(x, V0)
m, dm = aj.slope, aj.stderr      # pendiente = h*c/e y su error

e = 1.602176634e-19   # C
c = 299792458         # m/s
h = m * e / c
dh = dm * e / c
print(f'h = ({h*1e34:.2f} +/- {dh*1e34:.2f})e-34 J s')

plt.plot(x, V0, 'o', label='datos')
xx = np.linspace(x.min(), x.max(), 100)
plt.plot(xx, aj.intercept + m * xx, '-', label='ajuste')
plt.xlabel('1/lambda (1/m)')
plt.ylabel('V_0 (V)')
plt.legend()
plt.show()
