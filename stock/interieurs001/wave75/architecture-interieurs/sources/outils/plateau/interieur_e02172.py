"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02172'
SCENE='E02172'
ROW={'origin': 'E02172', 'entrance_id': '102172', 'model': 'Cite11', 'sx': '1.332777736', 'sy': '1.114230990', 'sz': '1.100862048', 'shell_width': '22.177421520', 'shell_depth': '11.272827374', 'ground_storey_height': '4.001203487', 'upper_storey_height': '3.465258380', 'storeys': '3', 'door_width': '3.012077682', 'door_height': '3.055221376', 'door_local_x': '0.000000000', 'threshold_x': '3031.320462704', 'threshold_z': '1780.849548950', 'outward_x': '-0.046060392', 'outward_z': '-0.998938657'}
PROFILE=['Bureau des copistes de modèles de toits', 'Bureau des copistes de modèles de toits', 'occupants partagent lettres et formes', 'bureau_des_copistes_de_modèles_de_toits', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:quillstand:modelarch']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
