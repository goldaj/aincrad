"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02571'
SCENE='E02571'
ROW={'origin': 'E02571', 'entrance_id': '102571', 'model': 'Cite1', 'sx': '1.249999973', 'sy': '1.082747340', 'sz': '1.194827551', 'shell_width': '20.799999548', 'shell_depth': '12.235034117', 'ground_storey_height': '4.046226810', 'upper_storey_height': '3.367344228', 'storeys': '3', 'door_width': '2.824999939', 'door_height': '2.968893207', 'door_local_x': '0.000000000', 'threshold_x': '3874.984561005', 'threshold_z': '1855.001162720', 'outward_x': '0.226311307', 'outward_z': '-0.974055025'}
PROFILE=['Cercle des croquis de pots', 'Cercle des croquis de pots', 'occupants partagent graphique et formes', 'cercle_des_croquis_de_pots', 'graphique', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:bottle:slate']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
