"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01360'
SCENE='E01360'
ROW={'origin': 'E01360', 'entrance_id': '101360', 'model': 'Cite5', 'sx': '1.227777832', 'sy': '1.054467201', 'sz': '0.968103450', 'shell_width': '20.430223133', 'shell_depth': '9.913379328', 'ground_storey_height': '3.940543931', 'upper_storey_height': '3.279392996', 'storeys': '3', 'door_width': '2.774777901', 'door_height': '2.891349066', 'door_local_x': '0.000000000', 'threshold_x': '2581.021394577', 'threshold_z': '1618.291852112', 'outward_x': '-0.086460245', 'outward_z': '-0.996255302'}
PROFILE=['Maison des dessins de carreaux', 'Maison des dessins de carreaux', 'occupants partagent graphique et formes', 'maison_des_dessins_de_carreaux', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:slate:tilemodel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
