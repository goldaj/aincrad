"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l1233'
SCENE='L1233'
ROW={'origin': 'L1233', 'entrance_id': '301233', 'model': 'Logette5', 'sx': '1.571165681', 'sy': '0.969200015', 'sz': '1.513331413', 'shell_width': '14.655833471', 'shell_depth': '9.540041229', 'ground_storey_height': '3.924290861', 'upper_storey_height': '3.209021250', 'storeys': '2', 'door_width': '2.900371847', 'door_height': '2.788388443', 'door_local_x': '4.724495202', 'threshold_x': '2554.915399028', 'threshold_z': '3875.189938686', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer des mesures de planche', 'Foyer des mesures de planche', 'apprenti menuisier mesure petits modèles', 'wood_measure2', 'formes', 'effets', 'plans', '63503c', 'a48764', '8b6656', 'e8e0d2', '504033', 'framed:measure:moulding']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
