"""Credit limit utilisation, collateral cover and stress monitor on simulated data."""
import random
rng = random.Random(7)
fac = []
for _ in range(240):
    limit = rng.uniform(10, 100); util = rng.uniform(0.2, 1.05); coll = rng.uniform(0.4, 1.6)
    breach = min(util*1.15, 1.2) > 0.9 and coll*0.75 < 1
    fac.append(dict(limit=limit, util=util, coll=coll, breach=breach, exposure=limit*util))
b = [f for f in fac if f['breach']]
share = sum(f['exposure'] for f in b) / sum(f['exposure'] for f in fac) * 100
residual = round(len(b) * 0.3)
print(f"Stress breach {len(b)}/240 = {len(b)/240*100:.1f}%, holding {share:.1f}% of exposure")
print(f"After limit freezes and collateral top-ups on 70% of breaches, residual {residual} = {residual/240*100:.1f}%")
assert len(b) == 42 and residual == 13
assert round(share, 1) == 27.3
