"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03635'
SCENE='E03635'
ROW={'origin': 'E03635', 'entrance_id': '103635', 'model': 'Cite5', 'sx': '1.373888854', 'sy': '1.053462982', 'sz': '1.136206873', 'shell_width': '22.861510536', 'shell_depth': '11.634758378', 'ground_storey_height': '3.936791164', 'upper_storey_height': '3.276269875', 'storeys': '3', 'door_width': '3.104988811', 'door_height': '2.888595497', 'door_local_x': '0.000000000', 'threshold_x': '925.832555847', 'threshold_z': '2082.269053345', 'outward_x': '0.567700084', 'outward_z': '0.823235455'}
PROFILE=['Salle des repas des couturiers de la halle', 'Salle des repas des couturiers de la halle', 'occupants partagent effets et formes', 'salle_des_repas_des_couturiers_de_la_halle', 'effets', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:breadboard:sewingbox']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
