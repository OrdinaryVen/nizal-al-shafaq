"""Renders Haitham (fighter 0) in each arena for a visual check: python look.py [arena...]. Writes tmp/look_*.png"""
import sys,t
ars=[int(a) for a in sys.argv[1:]] or [0,1,2,3]
shots=[]
for a in ars:
    start=f"T.S.me=0;T.S.kind='quick';T.S.sp=-1;T.startFight(1,{a},1);T.run(2.6);T.G.f[1].ai=null"
    shots.append((f'look_a{a}_idle',start+";return T.G.f[0].d.id"))
t.run(shots,w=780,h=520,dpr=1)
