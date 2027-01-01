"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02925'
SCENE='E02925'
ROW={'origin': 'E02925', 'entrance_id': '102925', 'model': 'Cite11', 'sx': '0.934999982', 'sy': '1.150546670', 'sz': '0.837068960', 'shell_width': '15.558399699', 'shell_depth': '8.571586146', 'ground_storey_height': '4.131613092', 'upper_storey_height': '3.578200144', 'storeys': '3', 'door_width': '2.113099959', 'door_height': '3.154798969', 'door_local_x': '0.000000000', 'threshold_x': '2682.661600952', 'threshold_z': '1929.778328247', 'outward_x': '0.663012120', 'outward_z': '0.748608662'}
PROFILE=['Cercle des petits jeux de lecture', 'Cercle des petits jeux de lecture', 'occupants partagent jetons et volumes', 'cercle_des_petits_jeux_de_lecture', 'jetons', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:gameboard:bookrest']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
