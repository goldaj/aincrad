"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00653'
SCENE='E00653'
ROW={'origin': 'E00653', 'entrance_id': '100653', 'model': 'Cite7', 'sx': '0.941111132', 'sy': '1.101333618', 'sz': '1.142241356', 'shell_width': '15.660089233', 'shell_depth': '11.696551488', 'ground_storey_height': '3.954889023', 'upper_storey_height': '3.425147552', 'storeys': '3', 'door_width': '2.126911158', 'door_height': '3.019856781', 'door_local_x': '0.000000000', 'threshold_x': '3780.449986420', 'threshold_z': '1446.752494507', 'outward_x': '-0.124813744', 'outward_z': '0.992180190'}
PROFILE=['Foyer des repas de la petite école de dessin', 'Foyer des repas de la petite école de dessin', 'occupants partagent effets et graphique', 'foyer_des_repas_de_la_petite_école_de_dessin', 'effets', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:breadboard:slate']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
