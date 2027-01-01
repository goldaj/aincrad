"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02435'
SCENE='E02435'
ROW={'origin': 'E02435', 'entrance_id': '102435', 'model': 'Cite11', 'sx': '1.049444458', 'sy': '0.992848635', 'sz': '1.180172393', 'shell_width': '17.462755773', 'shell_depth': '12.084965301', 'ground_storey_height': '3.565319447', 'upper_storey_height': '3.087759254', 'storeys': '3', 'door_width': '2.371744474', 'door_height': '2.722390956', 'door_local_x': '0.000000000', 'threshold_x': '2125.266141663', 'threshold_z': '1839.430754395', 'outward_x': '-0.473934513', 'outward_z': '0.880560093'}
PROFILE=['Salle des maquettes de portes', 'Salle des maquettes de portes', 'occupants partagent formes et carte', 'salle_des_maquettes_de_portes', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:modelarch:bookrest']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
