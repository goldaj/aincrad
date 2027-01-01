"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03070'
SCENE='E03070'
ROW={'origin': 'E03070', 'entrance_id': '103070', 'model': 'Cite7', 'sx': '1.152222207', 'sy': '0.982790112', 'sz': '0.843965529', 'shell_width': '19.172977524', 'shell_depth': '8.642207017', 'ground_storey_height': '3.529199294', 'upper_storey_height': '3.056477250', 'storeys': '3', 'door_width': '2.604022188', 'door_height': '2.694810488', 'door_local_x': '0.000000000', 'threshold_x': '2280.554970856', 'threshold_z': '1958.463705139', 'outward_x': '-0.526510705', 'outward_z': '0.850168500'}
PROFILE=['Atelier des gabarits de courbes', 'Atelier des gabarits de courbes', 'occupants partagent formes et graphique', 'atelier_des_gabarits_de_courbes', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:measure:top']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
