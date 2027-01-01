"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1363'
SCENE='L1363'
ROW={'origin': 'L1363', 'entrance_id': '301363', 'model': 'Logette0', 'sx': '1.199362040', 'sy': '0.985400021', 'sz': '1.224722743', 'shell_width': '11.187649105', 'shell_depth': '7.720652172', 'ground_storey_height': '3.989884685', 'upper_storey_height': '3.262659470', 'storeys': '3', 'door_width': '2.214022325', 'door_height': '2.834995861', 'door_local_x': '0.000000000', 'threshold_x': '3075.567357336', 'threshold_z': '3540.899902419', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Foyer des pièces d apprentissage', 'Foyer des pièces d apprentissage', 'apprenti mesure et trie échantillons', 'pieces_apprentissage', 'formes', 'effets', 'jetons', '63503c', 'a48764', '6f728a', 'ded9ca', '504033', 'counter:scale:measure']
INDEX=16
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
