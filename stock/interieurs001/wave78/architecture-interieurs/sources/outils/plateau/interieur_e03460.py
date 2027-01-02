"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03460'
SCENE='E03460'
ROW={'origin': 'E03460', 'entrance_id': '103460', 'model': 'Cite3', 'sx': '1.367777749', 'sy': '1.131076097', 'sz': '1.183620680', 'shell_width': '22.759821736', 'shell_depth': '12.120275761', 'ground_storey_height': '4.061694266', 'upper_storey_height': '3.517646663', 'storeys': '3', 'door_width': '3.091177712', 'door_height': '3.101410659', 'door_local_x': '0.000000000', 'threshold_x': '2239.749009399', 'threshold_z': '2028.664658813', 'outward_x': '0.263873048', 'outward_z': '-0.964557419'}
PROFILE=['Cabinet des flacons de reliefs en bois peint', 'Cabinet des flacons de reliefs en bois peint', 'occupants partagent formes et graphique', 'cabinet_des_flacons_de_reliefs_en_bois_peint', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:bottle:moulding']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
