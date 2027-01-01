"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01216'
SCENE='E01216'
ROW={'origin': 'E01216', 'entrance_id': '101216', 'model': 'Cite3', 'sx': '1.191666663', 'sy': '1.041920781', 'sz': '0.887068985', 'shell_width': '19.829333275', 'shell_depth': '9.083586408', 'ground_storey_height': '3.741537525', 'upper_storey_height': '3.240373629', 'storeys': '3', 'door_width': '2.693166659', 'door_height': '2.856946782', 'door_local_x': '0.000000000', 'threshold_x': '2415.730856056', 'threshold_z': '1593.059516296', 'outward_x': '0.119097158', 'outward_z': '0.992882605'}
PROFILE=['Atelier des panneaux de guilde', 'Atelier des panneaux de guilde', 'occupants partagent formes et lettres', 'atelier_des_panneaux_de_guilde', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:moulding:quillstand']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
