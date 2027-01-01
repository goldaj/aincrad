"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03153'
SCENE='E03153'
ROW={'origin': 'E03153', 'entrance_id': '103153', 'model': 'Cite7', 'sx': '1.300555532', 'sy': '1.100832582', 'sz': '1.220689625', 'shell_width': '21.641244048', 'shell_depth': '12.499861756', 'ground_storey_height': '3.953089800', 'upper_storey_height': '3.423589329', 'storeys': '3', 'door_width': '2.939255502', 'door_height': '3.018482939', 'door_local_x': '0.000000000', 'threshold_x': '2658.314580688', 'threshold_z': '1977.043066101', 'outward_x': '0.611941243', 'outward_z': '0.790903227'}
PROFILE=['Maison des distillateurs de senteurs florales', 'Maison des distillateurs de senteurs florales', 'occupants partagent formes et herbier', 'maison_des_distillateurs_de_senteurs_florales', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bottle:planter']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
