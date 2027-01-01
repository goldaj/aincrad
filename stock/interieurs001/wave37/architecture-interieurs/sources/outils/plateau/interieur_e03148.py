"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03148'
SCENE='E03148'
ROW={'origin': 'E03148', 'entrance_id': '103148', 'model': 'Cite10', 'sx': '0.792222239', 'sy': '0.975547731', 'sz': '1.228448298', 'shell_width': '13.182578051', 'shell_depth': '12.579310568', 'ground_storey_height': '3.932432903', 'upper_storey_height': '3.033953443', 'storeys': '2', 'door_width': '1.790422259', 'door_height': '2.674951878', 'door_local_x': '0.000000000', 'threshold_x': '3014.303912964', 'threshold_z': '1976.375154419', 'outward_x': '-0.554263472', 'outward_z': '0.832341279'}
PROFILE=['Atelier des repères de jeux', 'Atelier des repères de jeux', 'occupants partagent jetons et plans', 'atelier_des_repères_de_jeux', 'jetons', 'effets', 'plans', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:gameboard:measure']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
