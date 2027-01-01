"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e00447'
SCENE='E00447'
ROW={'origin': 'E00447', 'entrance_id': '100447', 'model': 'Cite2', 'sx': '0.744444440', 'sy': '0.975141883', 'sz': '1.012931017', 'shell_width': '12.387555485', 'shell_depth': '10.372413615', 'ground_storey_height': '3.930796930', 'upper_storey_height': '3.032691256', 'storeys': '2', 'door_width': '1.682444435', 'door_height': '2.673839043', 'door_local_x': '0.000000000', 'threshold_x': '3148.645404778', 'threshold_z': '1382.823279419', 'outward_x': '-0.033678485', 'outward_z': '0.999432719'}
PROFILE=['École des petites roues et axes', 'École des petites roues et axes', 'artisans débutants travaillent modèles civils et mesures', 'axes_civils', 'maquette', 'effets', 'formes', '6a5546', 'ac9674', '87697e', 'e8e0d2', '554437', 'steppedbench:measure:moulding']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
