"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01744'
SCENE='E01744'
ROW={'origin': 'E01744', 'entrance_id': '101744', 'model': 'Cite6', 'sx': '1.353333359', 'sy': '0.964611530', 'sz': '1.047413799', 'shell_width': '22.519467089', 'shell_depth': '10.725517304', 'ground_storey_height': '3.888349079', 'upper_storey_height': '2.999941859', 'storeys': '2', 'door_width': '3.058533391', 'door_height': '2.644964816', 'door_local_x': '0.000000000', 'threshold_x': '4194.698517151', 'threshold_z': '1695.454226379', 'outward_x': '0.333477785', 'outward_z': '-0.942757958'}
PROFILE=['Atelier des petits cahiers botaniques', 'Atelier des petits cahiers botaniques', 'amateurs illustrent feuilles et carnets', 'cahiers_botaniques', 'herbier', 'effets', 'graphique', '594739', '9b826b', '65766c', 'e9dfcf', '44372c', 'lowcase:herbariumopen:slate']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
