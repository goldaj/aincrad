"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00836'
SCENE='E00836'
ROW={'origin': 'E00836', 'entrance_id': '100836', 'model': 'Cite5', 'sx': '1.354444395', 'sy': '1.036086082', 'sz': '1.176724118', 'shell_width': '22.537954735', 'shell_depth': '12.049654967', 'ground_storey_height': '3.871853690', 'upper_storey_height': '3.222227716', 'storeys': '3', 'door_width': '3.061044333', 'door_height': '2.840948038', 'door_local_x': '0.000000000', 'threshold_x': '2964.452576904', 'threshold_z': '1497.425783081', 'outward_x': '0.551500303', 'outward_z': '0.834174691'}
PROFILE=['Bureau des parcours des petites places', 'Bureau des parcours des petites places', 'occupants partagent carte et formes', 'bureau_des_parcours_des_petites_places', 'carte', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:routeboard:measure']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
