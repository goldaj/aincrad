"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03339'
SCENE='E03339'
ROW={'origin': 'E03339', 'entrance_id': '103339', 'model': 'Cite7', 'sx': '1.197777786', 'sy': '1.052669406', 'sz': '1.202586218', 'shell_width': '19.931022356', 'shell_depth': '12.314482873', 'ground_storey_height': '3.780135837', 'upper_storey_height': '3.273801852', 'storeys': '3', 'door_width': '2.706977796', 'door_height': '2.886419511', 'door_local_x': '0.000000000', 'threshold_x': '2571.945290833', 'threshold_z': '2004.732739563', 'outward_x': '-0.663403988', 'outward_z': '-0.748261417'}
PROFILE=['Salle des dessins de carreaux floraux', 'Salle des dessins de carreaux floraux', 'occupants partagent graphique et herbier', 'salle_des_dessins_de_carreaux_floraux', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:slate:herbariumopen']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
