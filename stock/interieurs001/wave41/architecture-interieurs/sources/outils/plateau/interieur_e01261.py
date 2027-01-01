"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01261'
SCENE='E01261'
ROW={'origin': 'E01261', 'entrance_id': '101261', 'model': 'Cite10', 'sx': '0.746666694', 'sy': '1.006024361', 'sz': '0.850000020', 'shell_width': '12.424533794', 'shell_depth': '8.704000205', 'ground_storey_height': '4.055284198', 'upper_storey_height': '3.128735762', 'storeys': '2', 'door_width': '1.687466729', 'door_height': '2.758518797', 'door_local_x': '0.000000000', 'threshold_x': '1887.698413849', 'threshold_z': '1603.826018066', 'outward_x': '0.489078005', 'outward_z': '0.872240050'}
PROFILE=['Maison des notaires de quartier', 'Maison des notaires de quartier', 'occupants partagent lettres et formes', 'maison_des_notaires_de_quartier', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:writingcase:quillstand']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
