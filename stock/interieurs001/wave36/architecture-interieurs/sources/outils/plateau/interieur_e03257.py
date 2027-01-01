"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03257'
SCENE='E03257'
ROW={'origin': 'E03257', 'entrance_id': '103257', 'model': 'Cite3', 'sx': '0.944444463', 'sy': '1.071855307', 'sz': '0.989655154', 'shell_width': '15.715555870', 'shell_depth': '10.134068774', 'ground_storey_height': '3.849032406', 'upper_storey_height': '3.333470004', 'storeys': '3', 'door_width': '2.134444487', 'door_height': '2.939027251', 'door_local_x': '0.000000000', 'threshold_x': '4411.895959320', 'threshold_z': '1997.169538574', 'outward_x': '-0.326393149', 'outward_z': '0.945234104'}
PROFILE=['Cercle des cahiers de jardin', 'Cercle des cahiers de jardin', 'occupants partagent volumes et herbier', 'cercle_des_cahiers_de_jardin', 'volumes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:ledgeropen:planter']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
