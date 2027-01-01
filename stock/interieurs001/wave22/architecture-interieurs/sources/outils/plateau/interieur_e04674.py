"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04674'
SCENE='E04674'
ROW={'origin': 'E04674', 'entrance_id': '104674', 'model': 'Cite7', 'sx': '1.276111115', 'sy': '1.087865353', 'sz': '1.056896535', 'shell_width': '21.234488955', 'shell_depth': '10.822620518', 'ground_storey_height': '3.906524481', 'upper_storey_height': '3.383261247', 'storeys': '3', 'door_width': '2.884011120', 'door_height': '2.982926797', 'door_local_x': '0.000000000', 'threshold_x': '3604.317060242', 'threshold_z': '2267.088349304', 'outward_x': '0.515038077', 'outward_z': '0.857167299'}
PROFILE=['Salle des jeux et collations', 'Salle des jeux et collations', 'amis partagent tables de jeu sans pari et repas', 'jeux_collations', 'jetons', 'effets', 'tasses', '63503c', 'a48764', '87697e', 'e9dfcf', '504033', 'counter:gameboard:breadboard']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
