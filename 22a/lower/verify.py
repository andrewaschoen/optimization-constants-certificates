"""Run all the lower-bound checks, using only the standard library."""
from pathlib import Path
import runpy
base=Path(__file__).parent
def load(name):return runpy.run_path(str(base/(name+'.py')))
def main():
    J=load('joint')
    S=load('spectrum')
    S['spectrum'](J['pkg'])
    L=load('check_local')
    L['check']()
    net,w=load('couple')['couple']()
    J['req'](net.lo>L['iv']('1.238254').hi and w.lo>L['iv']('1.143909').hi,'local bounds')
    load('angular')['checks']()
    C=load('confinement')
    a,b=C['core']()
    J['req'](a.r<J['val']('1.635843697').l and b.r<J['val']('.095618547').l,'moments')
    C['check_calibration']()
    load('leading_check')['leading']()
    load('ending')['final']()
if __name__=='__main__':main()
