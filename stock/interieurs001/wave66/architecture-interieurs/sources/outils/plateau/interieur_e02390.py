"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02390'
SCENE='E02390'
ROW={'origin': 'E02390', 'entrance_id': '102390', 'model': 'Cite11', 'sx': '0.699999993', 'sy': '1.100803018', 'sz': '1.018103462', 'shell_width': '11.647999879', 'shell_depth': '10.425379456', 'ground_storey_height': '3.952983636', 'upper_storey_height': '3.423497385', 'storeys': '3', 'door_width': '1.581999984', 'door_height': '3.018401874', 'door_local_x': '0.000000000', 'threshold_x': '2274.324544678', 'threshold_z': '1830.641305237', 'outward_x': '-0.553536932', 'outward_z': '0.832824631'}
PROFILE=['Salle de jeux des compagnons de jardin', 'Salle de jeux des compagnons de jardin', 'occupants partagent jetons et formes', 'salle_de_jeux_des_compagnons_de_jardin', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:gameboard:rake']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
