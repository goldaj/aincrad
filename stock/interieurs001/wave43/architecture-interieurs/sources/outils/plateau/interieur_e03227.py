"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03227'
SCENE='E03227'
ROW={'origin': 'E03227', 'entrance_id': '103227', 'model': 'Cite6', 'sx': '1.370555598', 'sy': '0.993196964', 'sz': '0.949999982', 'shell_width': '22.806045157', 'shell_depth': '9.727999815', 'ground_storey_height': '4.003576963', 'upper_storey_height': '3.088842559', 'storeys': '2', 'door_width': '3.097455652', 'door_height': '2.723346076', 'door_local_x': '0.000000000', 'threshold_x': '4049.962970428', 'threshold_z': '1990.578017273', 'outward_x': '-0.320116972', 'outward_z': '0.947378026'}
PROFILE=['Atelier des gabarits de passage', 'Atelier des gabarits de passage', 'occupants partagent formes et graphique', 'atelier_des_gabarits_de_passage', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:measure:moulding']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
