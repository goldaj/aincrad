"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02903'
SCENE='E02903'
ROW={'origin': 'E02903', 'entrance_id': '102903', 'model': 'Cite11', 'sx': '1.305555523', 'sy': '0.998912275', 'sz': '0.945689645', 'shell_width': '21.724443898', 'shell_depth': '9.683861966', 'ground_storey_height': '3.587093979', 'upper_storey_height': '3.106617175', 'storeys': '3', 'door_width': '2.950555481', 'door_height': '2.739017458', 'door_local_x': '0.000000000', 'threshold_x': '1282.138231754', 'threshold_z': '1916.361303101', 'outward_x': '0.036818125', 'outward_z': '-0.999321983'}
PROFILE=['Maison des conteurs à la chandelle', 'Maison des conteurs à la chandelle', 'occupants partagent lettres et formes', 'maison_des_conteurs_à_la_chandelle', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:ledgeropen:candlestand']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
