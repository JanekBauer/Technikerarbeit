# Rechnung zur Neubewertung 11.12.2026 (KI, Claude Code). Teil 1: %GRR, Vorschub, Drehzahl, Mechanik. Teil 2: Punkte.
import math
G=0.10; Gm=0.10*math.sqrt(0.7)
T={'NiTi-Form':10,'Edelstahl-Form':25,'Ø':26}
# sensor: sigma_e [um], f [1/s per axis], z axes, note
S={
 'LS-9006 (bis Ø 6)':(0.68,16000,1),
 'LS-9006D (2 Achsen, bis Ø 6)':(0.68,16000,2),
 'LS-9030':(2.3,16000,1),
 'LS-9030D (2 Achsen)':(2.3,16000,2),
 'Mitutoyo LSM-501S':(0.45,3200,1),
 'Aeroel XLS XY PLUS (2 Achsen)':(0.38,1500,2),
 'Nordson AccuScan 6012 (4 Achsen, σ 1,3)':(1.3,2400,4),
}
def vmax(s,f,z,Lw,K,T,g): # k needed
    sig_t=T*g/6
    N=(s/sig_t)**2
    return z*f*Lw/(N*K)
print('σ-Ziel je Wert:',{k:round(v*G/6,3) for k,v in T.items()}, 'mit Mechanik', round(10*Gm/6,3))
for Lw in (2,5,10):
  for K in (8,12):
    print(f'\n== Formwert-Fenster {Lw} mm, K={K}, NiTi-Form, Grenze 10 % / 8,37 %')
    for n,(s,f,z) in S.items():
      v1=vmax(s,f,z,Lw,K,10,G); v2=vmax(s,f,z,Lw,K,10,Gm)
      def t(v): return 3000/min(v,50)
      k50=z*f*Lw/(50*K); g50=6*s/(10*math.sqrt(k50))*100
      print(f'{n:40s} k50={k50:7.1f} %GRR50={g50:5.1f}  vmax={v1:6.1f} ({t(v1):5.0f}s)  mitMech vmax={v2:6.1f} ({t(v2):5.0f}s)')
# Edelstahl and Ø at Lw=2,K=8
print('\n== Edelstahl-Form und Ø, Fenster 2 mm, K=8, v=50')
for n,(s,f,z) in S.items():
  k=z*f*2/(50*8)
  print(f'{n:40s} ES-Form {6*s/(25*math.sqrt(k))*100:5.1f} %  Ø {6*s/(26*math.sqrt(k))*100:5.1f} %  ohneMittelung NiTi {6*s/10*100:5.0f} % Ø {6*s/26*100:4.0f} %')
# rotation speeds
for v in (50,25,10):
  for Lw in (2,10):
    for z in (1,2):
      n=v/(2*Lw*z)
      print(f'v={v} Lw={Lw} z={z}: {n*60:6.0f} U/min')
# 2D camera: field L, rotation needed n >= v/(2L)
for L in (24,38):
  for v in (50,25):
    n=v/(2*L); tz=L/v
    print(f'2D L={L} v={v}: {n*60:5.0f} U/min, Verweilzeit {tz:4.2f}s, Bilder bei 25/s: {25*tz:4.1f}, bei 40/s: {40*tz:4.1f}')
# tilt error
for D in (1,6.5):
  for a in (0.1,0.3,0.5,1.0):
    r=math.radians(a); print('Schräglage',D,a, round(D*1000*r*r/2,3),'µm')
# sag: tube Ø1x0.2 NiTi, simple-supported span L, deflection 5qL^4/384EI
def sag(D,t,E,rho,L):
  d=D-2*t; A=math.pi/4*(D**2-d**2); I=math.pi/64*(D**4-d**4)
  q=rho*A*9.81e-6  # N/mm (rho g/cm3 -> kg/mm3 *1e-6)
  return 5*q*L**4/(384*E*I)
for D,t,E,rho in ((1,0.2,40000,6.45),(6.35,0.254,193000,8.0)):
  print('Durchhang',D, [ (L, round(sag(D,t,E,rho,L),3)) for L in (150,300,545,1000)])
# vertical: weight of 3 m tube
for D,t,rho in ((1,0.2,6.45),(6.35,0.254,8.0)):
  A=math.pi/4*(D**2-(D-2*t)**2); m=A*3000*rho/1000
  print('Masse 3 m',D, round(m,1),'g')
w=[20.0,16.7,16.7,10.0,1.1,10.0,5.6,5.6,13.3,1.1]
def e(s): return sum(a*b for a,b in zip(w,s))/(4*sum(w))*100, sum(a*b for a,b in zip(w,s))/sum(w)
V={
# K1..K10, Szenario 1: Sensor wie LS-9030 (σ 2,3), Fenster 2 mm, K 8, 30 % Mechanik
"A alt (Cockpit)":[1,4,0,3,4,2,1,2,2,1],
"B alt (Cockpit)":[1,4,0,3,4,2,1,2,2,1],
"C alt (Cockpit)":[1,4,4,3,4,3,1,2,3,1],
"A' S1":[1,4,1,1,4,2,1,2,3,1],
"B' S1":[1,4,1,2,4,2,1,2,2,1],
"C' S1":[1,4,4,1,4,3,1,2,3,1],
"D S1":[1,4,3,1,1,3,2,2,3,1],
"E S1 (K1 vorl.)":[1,4,1,3,4,2,2,2,3,1],
# Szenario 2: Sensor σ<=0,7 µm (LS-9006-Klasse), 50 mm/s
"A' S2":[4,4,1,3,4,2,1,2,3,1],
"B' S2":[4,4,1,3,4,2,1,2,2,1],
"C' S2":[4,4,4,3,4,3,1,2,3,1],
"D S2":[4,4,3,3,1,3,2,2,3,1],
"E S2":[4,4,1,3,4,2,2,2,3,1],
}
for k,s in V.items():
  p,n=e(s); print(f"{k:20s} {n:4.2f} {p:5.1f} %")
