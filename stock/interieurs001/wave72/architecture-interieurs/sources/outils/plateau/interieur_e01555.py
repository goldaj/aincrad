"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01555'
SCENE='E01555'
ROW={'origin': 'E01555', 'entrance_id': '101555', 'model': 'Cite0', 'sx': '1.321666640', 'sy': '0.969880998', 'sz': '0.850862069', 'shell_width': '21.992532885', 'shell_depth': '8.712827585', 'ground_storey_height': '3.713674342', 'upper_storey_height': '3.016329904', 'storeys': '2', 'door_width': '2.986966606', 'door_height': '2.659413697', 'door_local_x': '0.000000000', 'threshold_x': '4304.906304626', 'threshold_z': '1660.752290039', 'outward_x': '0.345789559', 'outward_z': '-0.938312091'}
PROFILE=['Foyer des toupies des artisans du bois', 'Foyer des toupies des artisans du bois', 'occupants partagent jetons et formes', 'foyer_des_toupies_des_artisans_du_bois', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:top:modelarch']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
