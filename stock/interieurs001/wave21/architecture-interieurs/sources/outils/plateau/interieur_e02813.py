"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02813'
SCENE='E02813'
ROW={'origin': 'E02813', 'entrance_id': '102813', 'model': 'Cite9', 'sx': '1.036666644', 'sy': '1.112794757', 'sz': '1.038793155', 'shell_width': '17.250132958', 'shell_depth': '10.637241907', 'ground_storey_height': '4.158514006', 'upper_storey_height': '3.460791694', 'storeys': '3', 'door_width': '2.342866616', 'door_height': '3.051283223', 'door_local_x': '0.000000000', 'threshold_x': '3330.073163452', 'threshold_z': '1899.049461060', 'outward_x': '-0.200564986', 'outward_z': '-0.979680400'}
PROFILE=['Atelier du décor de bois et pierre', 'Atelier du décor de bois et pierre', 'artisans préparent échantillons de façade', 'deco_bois_pierre', 'maquette', 'effets', 'formes', '6a5546', 'ac9674', '8b6656', 'e3dac6', '554437', 'lowcase:modelarch:tilemodel']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
