"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03835'
SCENE='E03835'
ROW={'origin': 'E03835', 'entrance_id': '103835', 'model': 'Cite4', 'sx': '1.333888908', 'sy': '0.984119892', 'sz': '1.001724157', 'shell_width': '22.195911433', 'shell_depth': '10.257655370', 'ground_storey_height': '3.768195067', 'upper_storey_height': '3.060612864', 'storeys': '2', 'door_width': '3.014588933', 'door_height': '2.698456744', 'door_local_x': '0.000000000', 'threshold_x': '4801.323953247', 'threshold_z': '2114.139106445', 'outward_x': '-0.457408346', 'outward_z': '-0.889256771'}
PROFILE=['Remise des époussettes de bibliothèque', 'Remise des époussettes de bibliothèque', 'occupants partagent effets et lettres', 'remise_des_époussettes_de_bibliothèque', 'effets', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:duster:bookrest']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
