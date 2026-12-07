# Planck's constant with LEDs: fit of V0 against 1/lambda
# Python version of planck_fit.m
# Requires: numpy, scipy, matplotlib
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Example data (replace with your own)
lam = np.array([940, 630, 590, 525, 470, 400]) * 1e-9  # m
V0 = np.array([1.17, 1.82, 1.95, 2.21, 2.49, 2.95])     # V

# Linear fit: V0 = m*(1/lambda) + b
x = 1 / lam
aj = linregress(x, V0)
m, dm = aj.slope, aj.stderr      # slope = h*c/e and its error

e = 1.602176634e-19   # C
c = 299792458         # m/s
h = m * e / c
dh = dm * e / c
print(f'h = ({h*1e34:.2f} +/- {dh*1e34:.2f})e-34 J s')

plt.plot(x, V0, 'o', label='data')
xx = np.linspace(x.min(), x.max(), 100)
plt.plot(xx, aj.intercept + m * xx, '-', label='fit')
plt.xlabel('1/lambda (1/m)')
plt.ylabel('V_0 (V)')
plt.legend()
plt.show()
