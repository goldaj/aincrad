"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e01972'
SCENE='E01972'
ROW={'origin': 'E01972', 'entrance_id': '101972', 'model': 'Cite3', 'sx': '1.265555584', 'sy': '1.134712815', 'sz': '0.948275845', 'shell_width': '21.058844913', 'shell_depth': '9.710344657', 'ground_storey_height': '4.074753720', 'upper_storey_height': '3.528956856', 'storeys': '3', 'door_width': '2.860155619', 'door_height': '3.111382540', 'door_local_x': '0.000000000', 'threshold_x': '2395.400560722', 'threshold_z': '1754.283827515', 'outward_x': '0.113376619', 'outward_z': '0.993552083'}
PROFILE=['Cercle des tables à petits jeux', 'Cercle des tables à petits jeux', 'voisins partagent jetons et règles sans pari', 'tables_petits_jeux', 'jetons', 'effets', 'volumes', '735741', 'b18b5f', '627e78', 'ded9ca', '59422f', 'counter:gameboard:slate']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
