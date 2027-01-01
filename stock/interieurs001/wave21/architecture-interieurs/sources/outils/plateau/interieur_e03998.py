"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03998'
SCENE='E03998'
ROW={'origin': 'E03998', 'entrance_id': '103998', 'model': 'Cite3', 'sx': '0.813888878', 'sy': '1.062810659', 'sz': '0.999137927', 'shell_width': '13.543110935', 'shell_depth': '10.231172370', 'ground_storey_height': '3.816553078', 'upper_storey_height': '3.305341151', 'storeys': '3', 'door_width': '1.839388865', 'door_height': '2.914226828', 'door_local_x': '0.000000000', 'threshold_x': '3333.533496399', 'threshold_z': '2144.551155090', 'outward_x': '0.288029138', 'outward_z': '-0.957621645'}
PROFILE=['Maison des jeux au coin du feu', 'Maison des jeux au coin du feu', 'foyer partage jeux sans pari et carnets', 'jeux_coin_feu', 'jetons', 'effets', 'volumes', '6a5546', 'ac9674', '8b6656', 'e3dac6', '554437', 'chestdesk:gameboard:ledgeropen']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
