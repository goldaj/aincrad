"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01182'
SCENE='E01182'
ROW={'origin': 'E01182', 'entrance_id': '101182', 'model': 'Cite4', 'sx': '0.889444442', 'sy': '1.069454193', 'sz': '0.854310330', 'shell_width': '14.800355518', 'shell_depth': '8.748137784', 'ground_storey_height': '4.094940105', 'upper_storey_height': '3.326002541', 'storeys': '2', 'door_width': '2.010144439', 'door_height': '2.932443398', 'door_local_x': '0.000000000', 'threshold_x': '4139.058675690', 'threshold_z': '1584.119758911', 'outward_x': '-0.487250124', 'outward_z': '0.873262456'}
PROFILE=['Maison des cuisiniers de veille', 'Maison des cuisiniers de veille', 'occupants partagent formes et lettres', 'maison_des_cuisiniers_de_veille', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:breadboard:candlestand']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
