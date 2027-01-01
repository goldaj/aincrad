"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e03879'
SCENE='E03879'
ROW={'origin': 'E03879', 'entrance_id': '103879', 'model': 'Cite6', 'sx': '0.947222221', 'sy': '1.010610580', 'sz': '1.000000008', 'shell_width': '15.761777749', 'shell_depth': '10.240000086', 'ground_storey_height': '4.073771250', 'upper_storey_height': '3.142998905', 'storeys': '2', 'door_width': '2.140722218', 'door_height': '2.771094212', 'door_local_x': '0.000000000', 'threshold_x': '1949.870905457', 'threshold_z': '2131.381898193', 'outward_x': '0.504075485', 'outward_z': '0.863659600'}
PROFILE=['Maison des collations de quartier', 'Maison des collations de quartier', 'voisins partagent goûters et réserve de tasses', 'collations_quartier', 'pain', 'effets', 'tasses', '574b41', '988776', '9a7567', 'e9dfcf', '463b33', 'counter:breadboard:bottle']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
