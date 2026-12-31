"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0135'
SCENE='L0135'
ROW={'origin': 'L0135', 'entrance_id': '300135', 'model': 'Logette3', 'sx': '1.343794151', 'sy': '0.981599987', 'sz': '1.276212257', 'shell_width': '12.534911837', 'shell_depth': '8.045242071', 'ground_storey_height': '3.974498346', 'upper_storey_height': '3.250077555', 'storeys': '3', 'door_width': '2.480644002', 'door_height': '2.824063161', 'door_local_x': '0.000000000', 'threshold_x': '2240.403725082', 'threshold_z': '2828.429796261', 'outward_x': '-0.382683356', 'outward_z': '0.923879564'}
PROFILE=['Foyer des jeux de perles colorées', 'Foyer des jeux de perles colorées', 'famille trie perles de jeu sans pari', 'family_beads', 'jetons', 'effets', 'formes', '4f3d61', '9b68b2', '7e9c65', 'e1bce8', '56756b', 'vie']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
