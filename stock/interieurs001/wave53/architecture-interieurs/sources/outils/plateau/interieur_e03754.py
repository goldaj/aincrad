"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03754'
SCENE='E03754'
ROW={'origin': 'E03754', 'entrance_id': '103754', 'model': 'Cite4', 'sx': '1.316111151', 'sy': '1.092443347', 'sz': '0.908620674', 'shell_width': '21.900089548', 'shell_depth': '9.304275704', 'ground_storey_height': '4.182965576', 'upper_storey_height': '3.397498809', 'storeys': '2', 'door_width': '2.974411201', 'door_height': '2.995479657', 'door_local_x': '0.000000000', 'threshold_x': '1418.878184357', 'threshold_z': '2106.337630005', 'outward_x': '-0.417391292', 'outward_z': '0.908726862'}
PROFILE=['Foyer des tresseurs de paniers de marché', 'Foyer des tresseurs de paniers de marché', 'occupants partagent formes et lettres', 'foyer_des_tresseurs_de_paniers_de_marché', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:ledgeropen']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
