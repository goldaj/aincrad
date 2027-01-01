"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01774'
SCENE='E01774'
ROW={'origin': 'E01774', 'entrance_id': '101774', 'model': 'Cite4', 'sx': '0.976111112', 'sy': '1.082077265', 'sz': '1.057758577', 'shell_width': '16.242488911', 'shell_depth': '10.831447831', 'ground_storey_height': '4.143273847', 'upper_storey_height': '3.365260293', 'storeys': '2', 'door_width': '2.206011114', 'door_height': '2.967055860', 'door_local_x': '0.000000000', 'threshold_x': '3303.790552292', 'threshold_z': '1700.062012939', 'outward_x': '-0.215928389', 'outward_z': '-0.976409202'}
PROFILE=['Maison des soigneurs de vêtements', 'Maison des soigneurs de vêtements', 'occupants partagent formes et lettres', 'maison_des_soigneurs_de_vêtements', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:duster:loom']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
