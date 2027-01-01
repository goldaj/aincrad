"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03272'
SCENE='E03272'
ROW={'origin': 'E03272', 'entrance_id': '103272', 'model': 'Cite1', 'sx': '0.792222249', 'sy': '0.957116723', 'sz': '1.106896501', 'shell_width': '13.182578231', 'shell_depth': '11.334620165', 'ground_storey_height': '3.576745194', 'upper_storey_height': '2.976633009', 'storeys': '3', 'door_width': '1.790422284', 'door_height': '2.624414055', 'door_local_x': '0.000000000', 'threshold_x': '1103.235677185', 'threshold_z': '1989.800189209', 'outward_x': '0.078633088', 'outward_z': '-0.996903625'}
PROFILE=['Maison des jeux aux petites balances', 'Maison des jeux aux petites balances', 'occupants partagent jetons et formes', 'maison_des_jeux_aux_petites_balances', 'jetons', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:gameboard:scale']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
