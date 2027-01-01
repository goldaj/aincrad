"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02135'
SCENE='E02135'
ROW={'origin': 'E02135', 'entrance_id': '102135', 'model': 'Cite7', 'sx': '0.921666663', 'sy': '1.148371696', 'sz': '0.839655133', 'shell_width': '15.336533271', 'shell_depth': '8.598068558', 'ground_storey_height': '4.123802762', 'upper_storey_height': '3.571435976', 'storeys': '3', 'door_width': '2.082966658', 'door_height': '3.148835192', 'door_local_x': '0.000000000', 'threshold_x': '2658.328471375', 'threshold_z': '1782.285737610', 'outward_x': '0.639304828', 'outward_z': '0.768953403'}
PROFILE=['Salle des marchés de maquettes', 'Salle des marchés de maquettes', 'occupants partagent maquette et formes', 'salle_des_marchés_de_maquettes', 'maquette', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:scale:modelarch']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
