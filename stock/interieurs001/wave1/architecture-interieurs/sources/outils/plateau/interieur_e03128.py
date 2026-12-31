"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03128'
SCENE='E03128'
ROW={'origin': 'E03128', 'entrance_id': '103128', 'model': 'Cite9', 'sx': '0.921666669', 'sy': '1.160845876', 'sz': '0.833620701', 'shell_width': '15.336533367', 'shell_depth': '8.536275980', 'ground_storey_height': '4.338081038', 'upper_storey_height': '3.610230674', 'storeys': '3', 'door_width': '2.082966671', 'door_height': '3.183039391', 'door_local_x': '0.000000000', 'threshold_x': '1467.939481812', 'threshold_z': '1971.121528931', 'outward_x': '-0.405460692', 'outward_z': '0.914112481'}
PROFILE=['Maison des guides débutants', 'Guides débutants', "groupe d'entraide pour nouveaux arrivants", 'orientation', 'panneaux', 'bancs', 'cartes', '76523b', 'bca171', '526b50', 'e6d9ac', '796149', 'axes']
INDEX=21
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
