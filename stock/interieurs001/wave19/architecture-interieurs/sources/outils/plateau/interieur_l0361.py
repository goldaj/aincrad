"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0361'
SCENE='L0361'
ROW={'origin': 'L0361', 'entrance_id': '300361', 'model': 'Logette0', 'sx': '1.268910557', 'sy': '0.958000004', 'sz': '1.244968023', 'shell_width': '11.836397675', 'shell_depth': '7.848278415', 'ground_storey_height': '3.878942017', 'upper_storey_height': '3.171938014', 'storeys': '3', 'door_width': '2.342408888', 'door_height': '2.756166012', 'door_local_x': '0.000000000', 'threshold_x': '2524.366398354', 'threshold_z': '2944.642084740', 'outward_x': '0.923879433', 'outward_z': '0.382683672'}
PROFILE=['Logette des petits objets de bois', 'Logette des petits objets de bois', 'apprenti polisseur prépare petits modèles', 'objets_bois', 'formes', 'effets', 'maquette', '6a5546', 'ac9674', '9a7567', 'e5dcc9', '554437', 'pairedplinth:moulding:bridge']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
