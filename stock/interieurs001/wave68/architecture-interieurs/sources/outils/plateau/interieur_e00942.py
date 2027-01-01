"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00942'
SCENE='E00942'
ROW={'origin': 'E00942', 'entrance_id': '100942', 'model': 'Cite5', 'sx': '0.937222212', 'sy': '1.076637268', 'sz': '0.870689673', 'shell_width': '15.595377614', 'shell_depth': '8.915862253', 'ground_storey_height': '4.023393471', 'upper_storey_height': '3.348341904', 'storeys': '3', 'door_width': '2.118122200', 'door_height': '2.952139389', 'door_local_x': '0.000000000', 'threshold_x': '1561.670722809', 'threshold_z': '1516.596446533', 'outward_x': '-0.535974179', 'outward_z': '-0.844234375'}
PROFILE=['Foyer des repas après les parties de jeu', 'Foyer des repas après les parties de jeu', 'occupants partagent effets et jetons', 'foyer_des_repas_après_les_parties_de_jeu', 'effets', 'effets', 'jetons', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:breadboard:top']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
