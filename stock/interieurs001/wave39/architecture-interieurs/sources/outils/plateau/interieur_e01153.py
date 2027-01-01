"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01153'
SCENE='E01153'
ROW={'origin': 'E01153', 'entrance_id': '101153', 'model': 'Cite5', 'sx': '1.157222239', 'sy': '1.013483047', 'sz': '1.030172374', 'shell_width': '19.256178056', 'shell_depth': '10.548965113', 'ground_storey_height': '3.787386148', 'upper_storey_height': '3.151932278', 'storeys': '3', 'door_width': '2.615322260', 'door_height': '2.778970516', 'door_local_x': '0.000000000', 'threshold_x': '2307.602856541', 'threshold_z': '1577.801995239', 'outward_x': '0.030887413', 'outward_z': '0.999522870'}
PROFILE=['Maison des inspecteurs de jardins', 'Maison des inspecteurs de jardins', 'occupants partagent herbier et lettres', 'maison_des_inspecteurs_de_jardins', 'herbier', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:herbariumopen:planter']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
