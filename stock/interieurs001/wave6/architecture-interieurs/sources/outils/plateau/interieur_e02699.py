"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e02699'
SCENE='E02699'
ROW={'origin': 'E02699', 'entrance_id': '102699', 'model': 'Cite0', 'sx': '1.323888883', 'sy': '1.018855214', 'sz': '0.853448280', 'shell_width': '22.029511018', 'shell_depth': '8.739310384', 'ground_storey_height': '3.901196615', 'upper_storey_height': '3.168639716', 'storeys': '2', 'door_width': '2.991988876', 'door_height': '2.793700997', 'door_local_x': '0.000000000', 'threshold_x': '1891.723712463', 'threshold_z': '1880.203504639', 'outward_x': '0.666792662', 'outward_z': '-0.745243280'}
PROFILE=['Maison des amateurs de petits plats', 'Petits plats', 'voisins qui exposent tasses et plats décoratifs', 'petits_plats', 'tasses', 'desserte', 'pots', '496b73', '6ea3c2', '996790', 'afc7de', '687557', 'cabinet']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
