"""Low-voltage screening with 9 pF assumed at clamp node, one channel, with eight channels in phase for rail loading."""
import csv
import itertools
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

output = Path(__file__).resolve().parent
output.mkdir(exist_ok=True)
rows = []
for hz, rsrc, cin in itertools.product((1e6, 5e6, 12.5e6, 25e6), (20, 50, 100), (5.5e-12, 12e-12, 25e-12)):
    period = 1.0 / hz
    c = np.array([[100e-12 + 1e-12, -100e-12, 0],
                  [-100e-12, 100e-12 + 9e-12, 0],
                  [0, 0, cin]])
    inverse = np.linalg.inv(c)
    y = np.zeros(4)
    repeat = max(8, int(np.ceil(5e-6/period)))
    def run_segment(level, initial):
        def derivative(t, state):
            x, a, b, q = state
            high_current = max(0., (a - 3.05) / 35.)
            low_current = max(0., (-a - .35) / 35.)
            across = (x-a) / 10200
            into_b = (a-b) / 330
            return np.r_[inverse @ [(level-x)/(470+rsrc)-across, across-into_b-high_current+low_current, into_b-b/1e6], high_current]
        return solve_ivp(derivative, (0,period/2), initial, method='Radau', rtol=1e-5,
                         atol=[1e-7,1e-7,1e-7,1e-16], dense_output=True)
    # A short startup followed by repeated edges. Each half-cycle is solved separately.
    for i in range(repeat):
        y[3] = 0.0
        hi=run_segment(3.3,y)
        lo=run_segment(0.,hi.y[:,-1])
        y=lo.y[:,-1].copy()
    t=np.linspace(0.,period/2,301)
    rising=hi.sol(t)[2]
    falling=lo.sol(t)[2]
    crossings=[]
    for v in (rising,falling[::-1]):
        if v.min()>.8 or v.max()<2.: crossings.append(None)
        else: crossings.append(round(float((np.interp(2.,v,t)-np.interp(.8,v,t))/1.2*1e9),2))
    rows.append([int(hz),rsrc,cin*1e12,round(float(falling[-1]),4),round(float(rising[-1]),4),
                 *crossings,round(8*y[3]/period*1000,4)])
with (output/'logic-rc-screen.csv').open('w',newline='') as fh:
    w=csv.writer(fh);w.writerow(['signal_Hz','source_ohm','input_pF','end_low_V','end_high_V',
                     'rise_ns_per_V','fall_ns_per_V','eight_channel_mean_upper_clamp_mA']);w.writerows(rows)
for hz in sorted({r[0] for r in rows}):
    group=[r for r in rows if r[0]==hz]
    print(hz,max(r[3] for r in group),min(r[4] for r in group),max((max(v for v in r[5:7] if v is not None) for r in group if any(v is not None for v in r[5:7])),default=None))
