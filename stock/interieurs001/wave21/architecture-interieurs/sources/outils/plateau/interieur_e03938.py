"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03938'
SCENE='E03938'
ROW={'origin': 'E03938', 'entrance_id': '103938', 'model': 'Cite10', 'sx': '0.961111094', 'sy': '1.036324382', 'sz': '0.861206892', 'shell_width': '15.992888603', 'shell_depth': '8.818758579', 'ground_storey_height': '4.177423583', 'upper_storey_height': '3.222968827', 'storeys': '2', 'door_width': '2.172111072', 'door_height': '2.841601455', 'door_local_x': '0.000000000', 'threshold_x': '2701.518931274', 'threshold_z': '2136.294137268', 'outward_x': '-0.603486372', 'outward_z': '-0.797373312'}
PROFILE=['Atelier des écritoires portatifs', 'Atelier des écritoires portatifs', 'artisans préparent supports de lettres', 'ecritoires_portatifs', 'lettres', 'effets', 'volumes', '735741', 'b18b5f', '87697e', 'e9dfcf', '59422f', 'steppedbench:writingcase:bookrest']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
