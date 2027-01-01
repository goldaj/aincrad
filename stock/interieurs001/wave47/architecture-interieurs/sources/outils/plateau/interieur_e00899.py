"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00899'
SCENE='E00899'
ROW={'origin': 'E00899', 'entrance_id': '100899', 'model': 'Cite9', 'sx': '1.104444456', 'sy': '1.013273001', 'sz': '0.872413769', 'shell_width': '18.377955750', 'shell_depth': '8.933516995', 'ground_storey_height': '3.786601204', 'upper_storey_height': '3.151279032', 'storeys': '3', 'door_width': '2.496044471', 'door_height': '2.778394568', 'door_local_x': '0.000000000', 'threshold_x': '1792.415585632', 'threshold_z': '1513.054630737', 'outward_x': '0.469163307', 'outward_z': '0.883111426'}
PROFILE=['Atelier des mesures de planches', 'Atelier des mesures de planches', 'occupants partagent formes et graphique', 'atelier_des_mesures_de_planches', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:measure:breadboard']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
