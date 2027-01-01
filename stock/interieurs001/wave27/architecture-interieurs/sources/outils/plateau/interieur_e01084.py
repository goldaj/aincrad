"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01084'
SCENE='E01084'
ROW={'origin': 'E01084', 'entrance_id': '101084', 'model': 'Cite5', 'sx': '0.924444458', 'sy': '1.114920974', 'sz': '1.117241367', 'shell_width': '15.382755779', 'shell_depth': '11.440551595', 'ground_storey_height': '4.166459679', 'upper_storey_height': '3.467404228', 'storeys': '3', 'door_width': '2.089244475', 'door_height': '3.057113310', 'door_local_x': '0.000000000', 'threshold_x': '2080.937969360', 'threshold_z': '1549.320377197', 'outward_x': '0.557310413', 'outward_z': '-0.830304224'}
PROFILE=['Cercle des sonneurs de réunions de quartier', 'Cercle des sonneurs de réunions de quartier', 'occupants partagent lettres et formes', 'sonneurs_de_réunions_de_quartier', 'lettres', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:bell:writingcase']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
