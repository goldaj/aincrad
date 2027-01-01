"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04452'
SCENE='E04452'
ROW={'origin': 'E04452', 'entrance_id': '104452', 'model': 'Cite5', 'sx': '0.713333321', 'sy': '1.092354059', 'sz': '0.869827581', 'shell_width': '11.869866459', 'shell_depth': '8.907034427', 'ground_storey_height': '4.082127119', 'upper_storey_height': '3.397221124', 'storeys': '3', 'door_width': '1.612133305', 'door_height': '2.995234830', 'door_local_x': '0.000000000', 'threshold_x': '4238.929017334', 'threshold_z': '2231.093469849', 'outward_x': '-0.354943786', 'outward_z': '0.934887645'}
PROFILE=['Atelier des modèles de baies', 'Atelier des modèles de baies', 'occupants partagent formes et graphique', 'atelier_des_modèles_de_baies', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:modelarch:beadtray']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
