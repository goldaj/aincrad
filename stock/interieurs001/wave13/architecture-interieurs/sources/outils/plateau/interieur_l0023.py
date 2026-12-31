"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0023'
SCENE='L0023'
ROW={'origin': 'L0023', 'entrance_id': '300023', 'model': 'Logette1', 'sx': '1.372907710', 'sy': '1.054299951', 'sz': '1.326637875', 'shell_width': '12.806483118', 'shell_depth': '8.363125166', 'ground_storey_height': '4.268860500', 'upper_storey_height': '3.490787136', 'storeys': '2', 'door_width': '2.534387632', 'door_height': '3.033220958', 'door_local_x': '-4.128333484', 'threshold_x': '3289.125138202', 'threshold_z': '2635.560746429', 'outward_x': '-0.653156655', 'outward_z': '0.757222810'}
PROFILE=['Logette du frère et de la soeur jardiniers', 'Logette du frère et de la soeur jardiniers', 'fratrie qui cultive des pousses en pot', 'siblings_garden', 'pots', 'effets', 'herbier', '474f32', '97ba6c', '6d5e90', 'cee8bc', '755667', 'vie']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
