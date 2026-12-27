% What a lower minimum load costs at 10 bar, solved with the MATLAB solver fminbnd.
% For a given current the thinnest safe membrane is best, so only the current density is left to choose.
F = 96485.33; R = 8.314462; M = 2.01588e-3; b = 0.10; d0 = 0.0115; hfr = 0.103; perm = 1.65e-16; T = 353.15;
u0 = 1.5184 - 1.5421e-3*T + 9.523e-5*T*log(T) + 9.84e-8*T^2;
rtot = (0.2 - b*log10(2.5/1.6))/0.9; i0 = 1.6/10^((1.8 - u0 - rtot*1.6)/b);
U = @(i,d,p) u0 + R*T/(2*F)*log(p) + b*log10(i/i0) + (rtot - hfr + d*hfr/d0).*i;
wc = @(p) 3*1.405/0.405*R*298.15*((350./p).^(0.405/(1.405*3)) - 1)/M/3.6e6/0.55;
m = @(i,d,p) (1 - 2*F*perm*p*1e5./d./i).*i*1e4/(2*F)*M*3600;
cost = @(i,d,p) 0.0893*(i*1e4.*U(i,d,p)/0.95/1e3./m(i,d,p) + wc(p)) + 5000*0.1258./(m(i,d,p)*5000);
% H2 in O2 at the minimum load equal to 1.5 % fixes the thinnest membrane: x/(0.2 i/(4F) + x) = 0.015
dmin = @(i,p,l) max(0.003, perm*p*1e5*(1 - 0.015)/0.015*4*F./(l*i));
load_min = (0.1:0.1:0.6)'; p = 10; [i_A_cm2, d_um, cost_EUR_kg] = deal(zeros(6, 1));
for k = 1:6
    l = load_min(k); lo = max(0.2, perm*p*1e5*(1 - 0.015)/0.015*4*F/(l*0.03));      % 300 um is the thickest membrane
    [i_A_cm2(k), cost_EUR_kg(k)] = fminbnd(@(i) cost(i, dmin(i, p, l), p), lo, 4, optimset('TolX', 1e-9));
    d_um(k) = 1e4*dmin(i_A_cm2(k), p, l);
end
tab = table(load_min, i_A_cm2, d_um, cost_EUR_kg); disp(tab)
here = fileparts(mfilename('fullpath')); writetable(tab, fullfile(here, '..', 'results', 'matlab_min_load.csv'));
f = figure('Color', 'w', 'Position', [100 100 760 420]); yyaxis left; plot(100*load_min, cost_EUR_kg, 'o-', 'LineWidth', 1.6); ylabel('Hydrogen cost, EUR/kg')
yyaxis right; plot(100*load_min, d_um, 's-', 'LineWidth', 1.6); ylabel('Membrane thickness, \mum'); xlabel('Lowest load the stack must reach, %'); grid on
title('Price of flexibility at 10 bar (MATLAB, fminbnd)'); exportgraphics(f, fullfile(here, '..', 'figures', 'matlab_min_load.png'), 'Resolution', 160);
