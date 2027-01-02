"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04669'
SCENE='E04669'
ROW={'origin': 'E04669', 'entrance_id': '104669', 'model': 'Cite1', 'sx': '1.030000023', 'sy': '1.079198003', 'sz': '1.246551715', 'shell_width': '17.139200384', 'shell_depth': '12.764689560', 'ground_storey_height': '4.032962937', 'upper_storey_height': '3.356305789', 'storeys': '3', 'door_width': '2.327800052', 'door_height': '2.959160924', 'door_local_x': '0.000000000', 'threshold_x': '3197.275205688', 'threshold_z': '2255.811133423', 'outward_x': '0.323587157', 'outward_z': '-0.946198368'}
PROFILE=['Atelier des écritoires de modèles de tissage', 'Atelier des écritoires de modèles de tissage', 'occupants partagent lettres et formes', 'atelier_des_écritoires_de_modèles_de_tissage', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:writingcase:weavepanel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
