"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00425'
SCENE='E00425'
ROW={'origin': 'E00425', 'entrance_id': '100425', 'model': 'Cite4', 'sx': '1.106666649', 'sy': '1.096534610', 'sz': '0.838793100', 'shell_width': '18.414933039', 'shell_depth': '8.589241341', 'ground_storey_height': '4.198631021', 'upper_storey_height': '3.410222636', 'storeys': '2', 'door_width': '2.501066627', 'door_height': '3.006697900', 'door_local_x': '0.000000000', 'threshold_x': '3695.850502472', 'threshold_z': '1374.435549927', 'outward_x': '-0.165219742', 'outward_z': '0.986256780'}
PROFILE=['Foyer des fabricants de housses de livres', 'Foyer des fabricants de housses de livres', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_livres', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:sewingbox:shuttle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
