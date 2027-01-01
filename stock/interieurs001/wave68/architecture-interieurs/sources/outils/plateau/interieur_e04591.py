"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04591'
SCENE='E04591'
ROW={'origin': 'E04591', 'entrance_id': '104591', 'model': 'Cite9', 'sx': '1.216666647', 'sy': '0.998982012', 'sz': '0.963793100', 'shell_width': '20.245333005', 'shell_depth': '9.869241342', 'ground_storey_height': '3.733195780', 'upper_storey_height': '3.106834058', 'storeys': '3', 'door_width': '2.749666622', 'door_height': '2.739208678', 'door_local_x': '0.000000000', 'threshold_x': '3005.366251907', 'threshold_z': '2253.792681580', 'outward_x': '-0.254095585', 'outward_z': '0.967179112'}
PROFILE=['Atelier des navettes de cordage de passerelles', 'Atelier des navettes de cordage de passerelles', 'occupants partagent formes et carte', 'atelier_des_navettes_de_cordage_de_passerelles', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:shuttle:bridge']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
