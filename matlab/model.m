% High-pressure AEM cell: fit, check and cheapest design in MATLAB (fminsearch with a constraint by substitution).
F = 96485.33; R = 8.314462; M = 2.01588e-3; b = 0.10; d0 = 0.0115; hfr = 0.103; perm = 1.65e-16; T = 353.15;
u0 = 1.5184 - 1.5421e-3*T + 9.523e-5*T*log(T) + 9.84e-8*T^2;
rtot = (0.2 - b*log10(2.5/1.6))/0.9; i0 = 1.6/10^((1.8 - u0 - rtot*1.6)/b);
U = @(i,d,p) u0 + R*T/(2*F)*log(p) + b*log10(i/i0) + (rtot - hfr + d*hfr/d0).*i;
wc = @(p) 3*1.405/0.405*R*298.15*((350./p).^(0.405/(1.405*3)) - 1)/M/3.6e6/0.55;
m = @(i,d,p) (1 - 2*F*perm*p*1e5./d./i).*i*1e4/(2*F)*M*3600;
cost = @(i,d,p) 0.0893*(i*1e4.*U(i,d,p)/0.95/1e3./m(i,d,p) + wc(p)) + 5000*0.1258./(m(i,d,p)*5000);
% H2 in O2 at 20 % load equal to 1.5 % fixes the thinnest membrane: x/(0.2 i/(4F) + x) = 0.015
dmin = @(i,p) max(0.003, perm*p*1e5*(1 - 0.015)/0.015*4*F./(0.2*i));
P = [1.5 5 10 20 35 50 70 100]'; res = zeros(numel(P), 5);
for k = 1:numel(P)
    bad = @(i,d) 1e3*(max(0, d - 0.03)/0.03 + max(0, i - 4));   % 300 um and 4 A/cm2 are the upper limits
    f = @(x) cost(exp(x(1)), dmin(exp(x(1)), P(k)) + x(2)^2, P(k)) + bad(exp(x(1)), dmin(exp(x(1)), P(k)) + x(2)^2);
    is = max(1, 1.02*dmin(1, P(k))/0.03);
    x = fminsearch(f, [log(is) 0.001], optimset('TolX', 1e-10, 'TolFun', 1e-12, 'MaxFunEvals', 5000, 'MaxIter', 5000));
    if f(x) > 100, res(k,:) = [P(k) NaN NaN NaN NaN]; continue, end
    i = exp(x(1)); d = dmin(i, P(k)) + x(2)^2; res(k,:) = [P(k) i d*1e4 U(i,d,P(k)) cost(i,d,P(k))];
end
tab = array2table(res, 'VariableNames', {'p_bar','i_A_cm2','d_um','U_V','cost_EUR_kg'}); disp(tab)
here = fileparts(mfilename('fullpath')); writetable(tab, fullfile(here, '..', 'results', 'matlab_design.csv'));
f = figure('Color', 'w', 'Position', [100 100 760 420]); yyaxis left; plot(P, res(:,5), 'o-', 'LineWidth', 1.6); ylabel('Hydrogen cost, EUR/kg')
yyaxis right; plot(P, res(:,3), 's-', 'LineWidth', 1.6); ylabel('Membrane thickness, \mum'); xlabel('Cathode pressure, bar'); grid on
title('Cheapest AEM cell at each pressure (MATLAB)'); exportgraphics(f, fullfile(here, '..', 'figures', 'matlab_design.png'), 'Resolution', 160);
