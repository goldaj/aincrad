"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02998'
SCENE='E02998'
ROW={'origin': 'E02998', 'entrance_id': '102998', 'model': 'Cite9', 'sx': '1.375555583', 'sy': '1.008427382', 'sz': '1.095689679', 'shell_width': '22.889244907', 'shell_depth': '11.219862314', 'ground_storey_height': '3.768493125', 'upper_storey_height': '3.136209157', 'storeys': '3', 'door_width': '3.108755618', 'door_height': '2.765107880', 'door_local_x': '0.000000000', 'threshold_x': '3690.603148193', 'threshold_z': '1935.346005859', 'outward_x': '0.355270103', 'outward_z': '-0.934763689'}
PROFILE=["Cabinet des flacons aux motifs d'arche", "Cabinet des flacons aux motifs d'arche", 'occupants partagent formes et graphique', "cabinet_des_flacons_aux_motifs_d'arche", 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:bottle:modelarch']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
