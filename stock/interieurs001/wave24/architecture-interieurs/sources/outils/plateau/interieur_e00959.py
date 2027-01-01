"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00959'
SCENE='E00959'
ROW={'origin': 'E00959', 'entrance_id': '100959', 'model': 'Cite8', 'sx': '1.175000001', 'sy': '1.005532026', 'sz': '1.007758643', 'shell_width': '19.552000014', 'shell_depth': '10.319448503', 'ground_storey_height': '3.850182129', 'upper_storey_height': '3.127204602', 'storeys': '2', 'door_width': '2.655500002', 'door_height': '2.757168816', 'door_local_x': '0.000000000', 'threshold_x': '2721.807061157', 'threshold_z': '1527.802585144', 'outward_x': '0.505280900', 'outward_z': '0.862954930'}
PROFILE=['Salle des jeux et collations du quartier', 'Salle des jeux et collations du quartier', 'voisins partagent jeux sans pari et repas', 'jeu_collation_quartier', 'jetons', 'effets', 'tasses', '594739', '9b826b', '8a815f', 'e9dfcf', '44372c', 'chestdesk:gameboard:breadboard']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
