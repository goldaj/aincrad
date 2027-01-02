"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03994'
SCENE='E03994'
ROW={'origin': 'E03994', 'entrance_id': '103994', 'model': 'Cite3', 'sx': '0.906111110', 'sy': '0.951173961', 'sz': '0.970689659', 'shell_width': '15.077688875', 'shell_depth': '9.939862112', 'ground_storey_height': '3.415665695', 'upper_storey_height': '2.958151019', 'storeys': '3', 'door_width': '2.047811109', 'door_height': '2.608119002', 'door_local_x': '0.000000000', 'threshold_x': '1430.190493774', 'threshold_z': '2153.665949707', 'outward_x': '-0.390249111', 'outward_z': '0.920709309'}
PROFILE=['Salle des repas des couturiers de réserve', 'Salle des repas des couturiers de réserve', 'occupants partagent effets et formes', 'salle_des_repas_des_couturiers_de_réserve', 'effets', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:breadboard:sewingbox']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
