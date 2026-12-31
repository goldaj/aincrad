"""V5 additive plan contract fix. Decode atelier linear tuples to sRGB HTML strings.
Existing archived plans/geometry are not rewritten; new V5.1 plans only.
"""
import math,re
import commerce_v5 as V5


def html_ambient_color(value):
    if isinstance(value,str):
        if re.fullmatch(r'[0-9a-fA-F]{6}',value):return value.lower()
        raise ValueError('Expected six-digit HTML colour')
    if not isinstance(value,(tuple,list))or len(value)!=3:raise ValueError('Expected linear RGB triple')
    if any(isinstance(v,bool)or not isinstance(v,(int,float))or not math.isfinite(v)or not 0<=v<=1 for v in value):raise ValueError('Invalid linear RGB channel')
    # maillage.rgb(hex) decodes authored colour by raising channels to 2.2.
    # melange operates on these decoded linear values; invert that same transfer
    # (not an unrelated exact-sRGB transfer) to restore the project's hex convention.
    return ''.join(f'{round(255*float(v)**(1/2.2)):02x}'for v in value)


def construire(row,profile,cle=None):
    d=V5.construire(row,profile,cle)
    lighting=d.plan['eclairage']
    for key in ('fond','ambiant','brume'):lighting[key]=html_ambient_color(lighting[key])
    return d
