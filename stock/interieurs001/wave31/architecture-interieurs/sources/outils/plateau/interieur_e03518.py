"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03518'
SCENE='E03518'
ROW={'origin': 'E03518', 'entrance_id': '103518', 'model': 'Cite2', 'sx': '1.112222226', 'sy': '0.937554002', 'sz': '1.040517257', 'shell_width': '18.507377833', 'shell_depth': '10.654896710', 'ground_storey_height': '3.779280181', 'upper_storey_height': '2.915792946', 'storeys': '2', 'door_width': '2.513622230', 'door_height': '2.570773073', 'door_local_x': '0.000000000', 'threshold_x': '1300.227166443', 'threshold_z': '2052.389476624', 'outward_x': '-0.437900470', 'outward_z': '0.899023458'}
PROFILE=['Cercle des jeux et correspondances', 'Cercle des jeux et correspondances', 'occupants partagent jetons et lettres', 'cercle_des_jeux_et_correspondances', 'jetons', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:gameboard:writingcase']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
