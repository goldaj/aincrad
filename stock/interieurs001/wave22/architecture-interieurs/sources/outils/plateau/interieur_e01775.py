"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e01775'
SCENE='E01775'
ROW={'origin': 'E01775', 'entrance_id': '101775', 'model': 'Cite9', 'sx': '1.328888840', 'sy': '1.036343336', 'sz': '1.043965492', 'shell_width': '22.112710303', 'shell_depth': '10.690206642', 'ground_storey_height': '3.872815047', 'upper_storey_height': '3.223027775', 'storeys': '3', 'door_width': '3.003288779', 'door_height': '2.841653428', 'door_local_x': '0.000000000', 'threshold_x': '1228.830314941', 'threshold_z': '1710.131957703', 'outward_x': '0.478998323', 'outward_z': '0.877815816'}
PROFILE=['Maison des couturières au repos', 'Maison des couturières au repos', 'couple classe tissus et petits livres de modèles', 'couturieres_repos', 'textile', 'effets', 'volumes', '594739', '9b826b', '6c8390', 'e3dac6', '44372c', 'shelf:weavepanel:ledgeropen']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
