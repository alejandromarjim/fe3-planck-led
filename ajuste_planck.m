% Datos de ejemplo (sustituir por los propios)
lambda = [940 630 590 525 470 400]' * 1e-9;   % m
V0     = [1.17 1.82 1.95 2.21 2.49 2.95]';    % V

% Ajuste lineal: V0 = m*(1/lambda) + b
mdl = fitlm(1./lambda, V0);
m  = mdl.Coefficients.Estimate(2);   % pendiente = h*c/e
dm = mdl.Coefficients.SE(2);         % su error estandar

e = 1.602176634e-19;   % C
c = 299792458;         % m/s
h  = m * e / c;
dh = dm * e / c;
fprintf('h = (%.2f +/- %.2f)e-34 J s\n', h*1e34, dh*1e34);

plot(mdl);
xlabel('1/lambda (1/m)');  ylabel('V_0 (V)');
