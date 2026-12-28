"""Le banc de pierre et les beaux jours de la promenade sud, dans le plan V2."""
from math import cos, sin, tau
from random import Random

# Le banc lui-même et ses trois pieds restent dans le lot du mobilier.
BANC = (-250., 4728.)
PARVIS = (-303., 4706., 143., 72.)
ARBRES = tuple((-290.+21.*i, 4716.) for i in range(6))
FOSSE = 3.18
# Le banc de la carte occupe une bande de seize mètres. Deux jardinières
# inégales prolongent l'assise de 4,60 m, avec deux passages libres.
BACS = ((-255.51, 4728.17, 3.684, 1.41, .621),
        (-243.88, 4728.04, 4.472, 1.62, .558))


def graines():
    """Laisser respirer le milieu des fosses. Deux vagues de couleur sous chaque feuillu."""
    g = Random(24728)
    bordures = ((16, 20), (10, 4), (10, 12), (15, 23), (20, 10), (4, 23))
    for (x, z), palette in zip(ARBRES, bordures, strict=True):
        a = g.uniform(0., tau)
        for k in range(61):
            t = a + g.gauss(0., .659) + (.0 if k%3 else .477*tau)
            r = g.uniform(1.48, 2.718)
            accent = .712 if cos(t-a)>.0 else .164
            typ = palette[1] if g.random()<accent else palette[0]
            yield (x+r*cos(t), z+r*sin(t), g.uniform(.627, 1.063), typ, g.uniform(0., tau))


def site(sol):
    from terrain import local

    u, v = local(*BANC)
    y = sol.altitude(u, v)
    bacs = []
    for x, z, l, p, h in BACS:
        a, b = local(x, z)
        bacs.append([round(a-u, 3), round(sol.altitude(a,b)-y, 4), round(b-v, 3), l, p, h])
    return {"centre": [u, v], "y": round(y, 4), "genre": "halte",
            "rayon": 9.82, "banque": "bacs", "bacs": bacs}
