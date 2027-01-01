"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04157'
SCENE='E04157'
ROW={'origin': 'E04157', 'entrance_id': '104157', 'model': 'Cite10', 'sx': '0.962777788', 'sy': '1.041536331', 'sz': '1.222413728', 'shell_width': '16.020622398', 'shell_depth': '12.517516576', 'ground_storey_height': '4.198432951', 'upper_storey_height': '3.239177990', 'storeys': '2', 'door_width': '2.175877802', 'door_height': '2.855892620', 'door_local_x': '0.000000000', 'threshold_x': '839.658022156', 'threshold_z': '2171.490508423', 'outward_x': '-0.570713587', 'outward_z': '-0.821149196'}
PROFILE=['Salle des jeux de mesure', 'Salle des jeux de mesure', 'occupants partagent jetons et plans', 'salle_des_jeux_de_mesure', 'jetons', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:gameboard:measure']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
