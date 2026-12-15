# Rechnung Konzept F (drehendes Rohr, ein Sensor auf Schlitten, 50 mm/s). KI (Claude Code), 15.12.2026.
# Rechenbasis wie Neubewertung 11.12.2026, ohne Wurzel 2: %GRR = 6*s/(T*sqrt(k)), k = z*f*Lw/(v*K) je Messfahrt.
import math
v=50.0; f=16000; Lw=2.0; s=2.3          # mm/s, 1/s je Achse [A fuer D], mm, um [S]
G=10.0; Gm=10*math.sqrt(0.7)            # Grenze 10 %, mit 30 % Mechanikanteil 8,37 %
print(f'Grenze mit Mechanik: {Gm:.2f} %')
for name,z in (('LS-9030',1),('LS-9030D',2)):
    P=2*Lw*z; n=v/P*60
    print(f'\n{name}: z={z}, Steigung P={P:.0f} mm, Drehzahl {n:.0f} U/min')
    for K in (8,10):
        for m in (1,2,4):
            k=m*z*f*Lw/(v*K)
            g=600*s/(10*math.sqrt(k)); smax=Gm/100*10*math.sqrt(k)/6
            ges=g/math.sqrt(0.7)
            print(f'  K={K:2d} Fahrten={m}: k={k:5.0f}  NiTi-Form {g:5.1f} % (Sensor)  Sensor-sigma max fuer 8,37 %: {smax:4.2f} um   ES-Form {600*s/(25*math.sqrt(k)):4.1f} %  Ø {600*s/(26*math.sqrt(k)):4.1f} %')
    # Fleck je Winkelklasse (K=8) in einer Fahrt
    t=Lw/v/(K:=8)*(1 if z==1 else 2)  # Zeit je Klasse
    print(f'  Fleck je Klasse (K=8): {t*1000:.0f} ms, {v*t:.2f} mm lang, {180/8:.1f} Grad, {f*t:.0f} Abtastungen je Achse')
    w=2*math.pi*n/60
    print(f'  Fliehkraft: Bogen e hebt das Rohr erst ab e > g/w^2 = {9810/w**2:.1f} mm')
# Taktzeit
for m,lab in ((1,'1 Fahrt'),(2,'Hin+Rueck'),(4,'2x Hin+Rueck')):
    t=m*3000/v + m*2 + 40   # Fahrt + je 2 s Rampe/Umkehr [A] + 40 s Einlegen/Entnehmen [A]
    print(f'Taktzeit 3 m, {lab}: {t:.0f} s = {t/60:.1f} min')
# Durchhang und Biegespannung (Durchlauftraeger), Rohre wie Neubewertung
def sag(D,t,E,rho,L):
    d=D-2*t; A=math.pi/4*(D**2-d**2); I=math.pi/64*(D**4-d**4); q=rho*A*9.81e-6
    return 5*q*L**4/(384*E*I), q*L**2/8/(I/(D/2))
for D,t,E,rho,lab in ((1,0.2,40000,6.45,'NiTi Ø1x0,2'),(6.35,0.254,193000,8.0,'Edelstahl Ø6,35x0,254')):
    for L in (80,150,300):
        y,sig=sag(D,t,E,rho,L)
        print(f'{lab}: Stuetzweite {L} mm: Durchhang {y*1000:6.1f} um, Biegespannung {sig:5.2f} MPa (Einfeld, oben abgeschaetzt)')
# Kippfehler D*a^2/2 bei Neigung durch Durchhang zwischen Schlittenstuetzen
for D in (1,6.5):
    for a in (0.1,0.3):
        r=math.radians(a); print(f'Kippung Ø{D} {a} Grad: {D*1000*r*r/2:.3f} um')
# Verdrillung NiTi Ø1x0,2 bei angenommenem Reibmoment 1 Nmm verteilt, Antrieb beidseitig
Gs=15000; J=math.pi/32*(1-0.6**4); Lr=3000; Tq=1.0
phi1=Tq*Lr/(2*Gs*J); phi2=phi1/4
print(f'Verdrillung (verteiltes Reibmoment {Tq} Nmm [A]): einseitig {math.degrees(phi1):.0f} Grad, beidseitig {math.degrees(phi2):.0f} Grad, Schub {Tq*0.5/J:.1f} MPa')
