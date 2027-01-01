"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02310'
SCENE='E02310'
ROW={'origin': 'E02310', 'entrance_id': '102310', 'model': 'Cite3', 'sx': '0.768888873', 'sy': '0.969791234', 'sz': '1.181034454', 'shell_width': '12.794310850', 'shell_depth': '12.093792809', 'ground_storey_height': '3.482520320', 'upper_storey_height': '3.016050736', 'storeys': '3', 'door_width': '1.737688853', 'door_height': '2.659167562', 'door_local_x': '0.000000000', 'threshold_x': '3353.757369690', 'threshold_z': '1806.119326172', 'outward_x': '-0.265051288', 'outward_z': '-0.964234315'}
PROFILE=['Maison des copistes de recettes de jardin', 'Maison des copistes de recettes de jardin', 'occupants partagent lettres et herbier', 'maison_des_copistes_de_recettes_de_jardin', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:writingcase:herbariumopen']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
