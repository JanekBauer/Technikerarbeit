# Rechnung Konzept H (wie Konzept A, LS-9030, P 10 mm, K 8, zwei Luenetten am Schlitten).
# KI (Claude Code), 18.12.2026. Ohne Wurzel 2 (Festlegung 10.12.2026).
# %GRR = 6*s/(T*sqrt(k)), k = f*P/(v*K)   (Formwert ueber eine Umdrehung = 10 mm, Janek/Baidinger 18.12.)
import math
s=2.3; f=16000; T=10.0; L=3000; v=50.0; P=10.0; K=8   # um [S], 1/s [DB], um, mm, mm/s, mm, Klassen je 180 Grad
G=10*math.sqrt(0.7)                                   # Grenze 10 % [PH 2.6], Sensor-Anteil 70 % [A] -> 8,37 %
k=f*P/(v*K); g=600*s/(T*math.sqrt(k))
kreq=(600*s/(G*T))**2
print(f'k = {k:.0f} Abtastungen je Klasse, je Durchgang {k/2:.0f} (Klasse zweimal je Umdrehung)')
print(f'%GRR NiTi-Form {g:.2f} %  Edelstahl-Form {600*s/(25*math.sqrt(k)):.2f} %  Ø {600*s/(26*math.sqrt(k)):.2f} %  Grenze {G:.2f} %')
print(f'noetig k = {kreq:.0f}, Reserve {k/kreq:.2f}, sigma_e max {G/100*T*math.sqrt(k)/6:.2f} um, v max {f*P/(K*kreq):.0f} mm/s')
for KK in (8,10,12):
    kk=f*P/(v*KK); print(f'  K={KK:2d}: k={kk:.0f}  %GRR NiTi {600*s/(T*math.sqrt(kk)):.2f} %')
n=v/P*60; print(f'Drehzahl {n:.0f} U/min, Winkel je Abtastung {n/60*360/f:.3f} Grad')
for N in (64,200,256,2048):
    print(f'  gleitendes Mittel N={N:4d} im Controller ueberstreicht {N/f*n/60*360:.0f} Grad')
t=L/v+2+40; print(f'Takt 3 m: {t:.0f} s = {t/60:.1f} min;  Abtastungen je Rohr {f*L/v:.0f} (Speicher LS-9000: 400 000 [DB])')
# Freie Spannweite zwischen aeusserer Luenette und Rohrende, Eigenfrequenz gegen Drehzahl
om=2*math.pi*n/60
def rohr(D,d,E,rho,name):
    A=math.pi/4*(D*D-d*d)*1e-6; I=math.pi/64*(D**4-d**4)*1e-12; m=rho*A; q=m*9.81
    print(f'{name}: m={m*1e3:.2f} g/m, EI={E*I:.3g} Nm2')
    for Lf in (1.0,2.0,2.9):
        a=(math.pi/Lf)**2
        w0=math.sqrt(a*a*E*I/m)
        Fn=max(0,((2*om)**2-a*a*E*I/m)*m/a)        # Zug fuer 1. Eigenfrequenz = 2 x Drehfrequenz
        sag=5*q*Lf**4/(384*E*I)
        print(f'  frei {Lf:.1f} m: Durchhang ohne Zug (gelenkig) {sag*1e3:.0f} mm, 1. Eigenfreq. {w0*60/2/math.pi:.0f} U/min,'
              f' Zug fuer 2x Drehzahl {Fn:.0f} N ({Fn/(A*1e6):.0f} MPa), Seildurchhang dabei {q*Lf**2/(8*Fn)*1e3 if Fn>0 else 0:.1f} mm')
rohr(1.0,0.6,60e9,6450,'NiTi Ø1x0,2 [A], E 60 GPa [A]')
rohr(6.5,5.9,193e9,7900,'Edelstahl Ø6,5x0,3 [A]')
# Rohrbogen zwischen den Luenetten: Schlag an der Messstelle
for a in (20,30,40,60):
    for e in (0.5,2.0):   # Bogen mm je 1 m [A]
        R=1000**2/(8*e); s0=(2*a)**2/(8*R)*1000
        print(f'Luenetten +-{a} mm, Bogen {e} mm/m: Schlag an der Messstelle {s0:.1f} um')
# Schraeglage: Fehler D*alpha^2/2 = Mechanikbudget 0,09 um
for D in (1.0,6.5):
    al=math.sqrt(2*0.09/(D*1000)); print(f'Ø {D}: Schraeglage zulaessig {math.degrees(al):.2f} Grad')
for a in (20,30,40):
    for c in (0.02,0.05):
        print(f'  Luenetten +-{a} mm, Spiel {c} mm: Schraeglage {math.degrees(c/a):.2f} Grad')
