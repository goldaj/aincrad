"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02284'
SCENE='E02284'
ROW={'origin': 'E02284', 'entrance_id': '102284', 'model': 'Cite9', 'sx': '1.380555601', 'sy': '1.060185790', 'sz': '1.074137937', 'shell_width': '22.972445205', 'shell_depth': '10.999172475', 'ground_storey_height': '3.961914297', 'upper_storey_height': '3.297177807', 'storeys': '3', 'door_width': '3.120055659', 'door_height': '2.907029436', 'door_local_x': '0.000000000', 'threshold_x': '3617.021458588', 'threshold_z': '1801.913375244', 'outward_x': '0.371205756', 'outward_z': '-0.928550638'}
PROFILE=['Salle des recettes de collations', 'Salle des recettes de collations', 'occupants partagent tasses et graphique', 'salle_des_recettes_de_collations', 'tasses', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:breadboard:slate']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
