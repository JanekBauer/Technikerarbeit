# Rechnung Konzept G (Aufbau wie Konzept F, Sensor LS-9030 mit einer Messachse). KI (Claude Code), 15.12.2026.
# Rechenbasis wie Konzept F und Neubewertung 11.12.2026, ohne Wurzel 2:
# %GRR = 6*s/(T*sqrt(k)), k = Fahrten*z*f*Lw/(v*K)
import math
v=50.0; f=16000; Lw=2.0; s=2.3; z=1         # mm/s, 1/s [DB], mm [B], um [S], eine Messachse
Gm=10*math.sqrt(0.7)                         # Grenze 10 % [PH 2.6], 30 % Mechanik [A] -> 8,37 %
print(f'Grenze mit Mechanik: {Gm:.2f} %')
# Steigung: eine Achse braucht 180 Grad Drehung je 2-mm-Fenster -> P = 2*Lw*z = 4 mm
P=2*Lw*z; n=v/P*60; w=2*math.pi*n/60
print(f'LS-9030: Steigung P={P:.0f} mm, Drehzahl {n:.0f} U/min, Bogen hebt ab ab e > g/w^2 = {9810/w**2:.1f} mm')
for K in (8,10):
    for m in (1,2,4,6):
        k=m*z*f*Lw/(v*K); g=600*s/(10*math.sqrt(k)); smax=Gm/100*10*math.sqrt(k)/6
        print(f'  K={K:2d} Fahrten={m}: k={k:4.0f}  NiTi {g:5.1f} %  ES {600*s/(25*math.sqrt(k)):4.1f} %  Ø {600*s/(26*math.sqrt(k)):4.1f} %  sigma max {smax:4.2f} um')
K=8; t=Lw/v/K
print(f'Fleck je Klasse (K=8) je Fahrt: {t*1000:.0f} ms, {v*t:.2f} mm lang, {180/K:.1f} Grad, {f*t:.0f} Abtastungen')
# Variante G1: P = 8 mm, 375 U/min wie F, zweite Doppelfahrt um 90 Grad versetzt
t1=Lw/v/K*2
print(f'G1 (P 8 mm, 375 U/min, 2. Doppelfahrt +90 Grad): je Klasse 2 Fahrten x {f*t1:.0f} = {2*f*t1:.0f} Abtastungen, Fleck {v*t1:.2f} mm')
for m,lab in ((1,'1 Fahrt'),(2,'Hin+Rueck'),(4,'2x Hin+Rueck'),(6,'3x Hin+Rueck')):
    T=m*3000/v + m*2 + 40   # Fahrt + je 2 s Rampe/Umkehr [A] + 40 s Einlegen/Entnehmen [A]
    print(f'Taktzeit 3 m, {lab}: {T:.0f} s = {T/60:.1f} min')
# Verdrillung wie F (Reibmoment 1 Nmm [A], NiTi Ø1x0,2, beidseitig angetrieben), unabhaengig von der Drehzahl
Gs=15000; J=math.pi/32*(1-0.6**4); phi=1.0*3000/(2*Gs*J)/4
print(f'Verdrillung beidseitig: {math.degrees(phi):.0f} Grad, Versatz Hin/Rueck bis {2*math.degrees(phi):.0f} Grad')
