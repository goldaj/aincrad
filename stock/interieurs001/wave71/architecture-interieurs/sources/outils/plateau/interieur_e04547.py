"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04547'
SCENE='E04547'
ROW={'origin': 'E04547', 'entrance_id': '104547', 'model': 'Cite0', 'sx': '0.807222244', 'sy': '0.969010293', 'sz': '1.031034512', 'shell_width': '13.432178134', 'shell_depth': '10.557793407', 'ground_storey_height': '3.710340414', 'upper_storey_height': '3.013622013', 'storeys': '2', 'door_width': '1.824322271', 'door_height': '2.657026225', 'door_local_x': '0.000000000', 'threshold_x': '3597.682949371', 'threshold_z': '2238.189084778', 'outward_x': '-0.473012144', 'outward_z': '-0.881055907'}
PROFILE=['Atelier des navettes de dessin de parcours', 'Atelier des navettes de dessin de parcours', 'occupants partagent formes et carte', 'atelier_des_navettes_de_dessin_de_parcours', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:shuttle:routeboard']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
