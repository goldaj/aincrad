"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03570'
SCENE='E03570'
ROW={'origin': 'E03570', 'entrance_id': '103570', 'model': 'Cite5', 'sx': '0.819999987', 'sy': '1.081579089', 'sz': '1.040517258', 'shell_width': '13.644799791', 'shell_depth': '10.654896721', 'ground_storey_height': '4.041861056', 'upper_storey_height': '3.363710967', 'storeys': '3', 'door_width': '1.853199972', 'door_height': '2.965689862', 'door_local_x': '0.000000000', 'threshold_x': '2521.317192078', 'threshold_z': '2062.437130432', 'outward_x': '0.641449642', 'outward_z': '0.767165143'}
PROFILE=['Maison des clochettes de parcours des jardins', 'Maison des clochettes de parcours des jardins', 'occupants partagent carte et herbier', 'maison_des_clochettes_de_parcours_des_jardins', 'carte', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:bell:herbariumopen']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
