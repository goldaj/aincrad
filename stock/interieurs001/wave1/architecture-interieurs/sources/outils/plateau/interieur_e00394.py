"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e00394'
SCENE='E00394'
ROW={'origin': 'E00394', 'entrance_id': '100394', 'model': 'Cite11', 'sx': '1.208888925', 'sy': '1.059799194', 'sz': '0.876724167', 'shell_width': '20.115911718', 'shell_depth': '8.977655468', 'ground_storey_height': '3.805738907', 'upper_storey_height': '3.295975494', 'storeys': '3', 'door_width': '2.732088971', 'door_height': '2.905969391', 'door_local_x': '0.000000000', 'threshold_x': '3167.420502777', 'threshold_z': '1364.948041382', 'outward_x': '-0.302868919', 'outward_z': '0.953032223'}
PROFILE=['Cercle des récits de voyage', 'Récits de voyage', 'conteurs et guides', 'gradins', 'manuscrit', 'bancs', 'souvenirs', '674230', 'be8f5a', '7f3637', 'e2cc9c', '516753', 'theatre']
INDEX=1
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
