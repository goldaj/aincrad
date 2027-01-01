"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04973'
SCENE='E04973'
ROW={'origin': 'E04973', 'entrance_id': '104973', 'model': 'Cite11', 'sx': '1.213333318', 'sy': '1.132632971', 'sz': '1.243965495', 'shell_width': '20.189866411', 'shell_depth': '12.738206672', 'ground_storey_height': '4.067284998', 'upper_storey_height': '3.522488539', 'storeys': '3', 'door_width': '2.742133299', 'door_height': '3.105679606', 'door_local_x': '0.000000000', 'threshold_x': '3382.113824768', 'threshold_z': '2306.522854614', 'outward_x': '0.631758775', 'outward_z': '-0.775165047'}
PROFILE=['Cercle des lecteurs de botanique', 'Cercle des lecteurs de botanique', 'voisins partagent livres et feuilles séchées', 'lecteurs_botanique', 'herbier', 'effets', 'volumes', '594739', '9b826b', '8b6656', 'e3dac6', '44372c', 'shelf:herbariumopen:bookrest']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
