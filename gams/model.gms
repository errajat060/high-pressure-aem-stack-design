$title Cheapest high-pressure AEM electrolysis cell (NLP)
* Calibration data: doi:10.1016/j.powera.2023.100109
$offdigit
scalars F /96485.33/, R /8.314462/, MH /2.01588e-3/, T /353.15/, b /0.10/, d0 /0.0115/, hfr /0.103/, perm /1.65e-16/, u0, rtot, i0;
u0 = 1.5184 - 1.5421e-3*T + 9.523e-5*T*log(T) + 9.84e-8*T*T;
rtot = (0.2 - b*log10(2.5/1.6))/0.9;
i0 = 1.6/10**((1.8 - u0 - rtot*1.6)/b);
variable cost EUR per kg; positive variables i A per cm2, d membrane in 100 um, p bar, U V, x crossover in 1e-8 mol per s cm2, m kg per h m2, wc kWh per kg;
equations eU, eX, eM, eW, eH, obj;
eU..  U =e= u0 + R*T/(2*F)*log(p) + b*log10(i/i0) + (rtot - hfr + d*0.01*hfr/d0)*i;
eX..  x*d*0.01 =e= perm*p*1e5*1e8;
eM..  m =e= (i/(2*F) - x*1e-8)*1e4*MH*3600;
eW..  wc =e= 3*1.405/0.405*R*298.15*((350/p)**(0.405/(1.405*3)) - 1)/MH/3.6e6/0.55;
eH..  x*(1 - 0.015) =l= 0.015*0.2*i/(4*F)*1e8;
obj.. cost*m =e= 0.0893*(i*1e4*U/0.95/1000 + wc*m) + 5000*0.1258/5000;
i.lo = 0.2; i.up = 4; d.lo = 0.3; d.up = 3; p.lo = 1.5; p.up = 100; U.lo = 1; x.lo = 1e-3; m.lo = 1e-3;
i.l = 1.5; d.l = 1; p.l = 10; U.l = 1.8; x.l = 1; m.l = 0.5; wc.l = 2; cost.l = 6;
model aem / all /;
file out / '../results/gams_design.csv' /; put out; out.nd = 6; put 'p_bar,i_A_cm2,d_um,U_V,cost_EUR_kg' /;
solve aem using nlp minimizing cost; put p.l:0:4 ',' i.l:0:5 ',' (100*d.l):0:3 ',' U.l:0:5 ',' cost.l:0:6 /;
set k / 1*3 /; parameter pf(k) / 1 10, 2 35, 3 100 /;
* At 100 bar no cell meets the crossover limit. The solver reports "infeasible" and the row stays empty (NaN).
loop(k, p.fx = pf(k); solve aem using nlp minimizing cost;
  if(aem.modelstat <= 2, put p.l:0:4 ',' i.l:0:5 ',' (100*d.l):0:3 ',' U.l:0:5 ',' cost.l:0:6 /;
  else put pf(k):0:4 ',NaN,NaN,NaN,NaN' /;););
putclose;
