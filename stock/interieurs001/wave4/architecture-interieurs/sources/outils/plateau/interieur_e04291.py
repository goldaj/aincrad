"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e04291'
SCENE='E04291'
ROW={'origin': 'E04291', 'entrance_id': '104291', 'model': 'Cite10', 'sx': '0.865555549', 'sy': '1.032297015', 'sz': '0.941379310', 'shell_width': '14.402844338', 'shell_depth': '9.639724134', 'ground_storey_height': '4.161189268', 'upper_storey_height': '3.210443717', 'storeys': '2', 'door_width': '1.956155541', 'door_height': '2.830558416', 'door_local_x': '0.000000000', 'threshold_x': '4762.148529205', 'threshold_z': '2196.222194519', 'outward_x': '-0.512792264', 'outward_z': '-0.858512722'}
PROFILE=["Cercle des amateurs de scènes d'ombres", 'Scènes d’ombres', 'petit groupe de scènes de théâtre figuratives', 'ombres_doubles', 'masques', 'banquettes', 'textile', '5d4144', 'b99778', '86617e', 'e4d1ba', '57736e', 'theatre']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
