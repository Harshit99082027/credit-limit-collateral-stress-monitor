# Credit Limit Utilisation, Collateral Cover and Stress Monitor

Simulated data only (240 fictional facilities, fixed seed). Stresses utilisation up 15% and collateral value down 25%, flagging facilities that breach both tests.

Finding: 17.5% breach under stress and hold 27.3% of exposure. Action: limit freezes and collateral top-ups on breaching names first. Impact: residual breach falls to 5.4% of facilities.

Run: `python3 analysis.py`
