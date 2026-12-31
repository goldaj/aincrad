"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e03934'
SCENE='E03934'
ROW={'origin': 'E03934', 'entrance_id': '103934', 'model': 'Cite0', 'sx': '0.937777784', 'sy': '0.990699828', 'sz': '1.122413786', 'shell_width': '15.604622332', 'shell_depth': '11.493517164', 'ground_storey_height': '3.793389640', 'upper_storey_height': '3.081076464', 'storeys': '2', 'door_width': '2.119377793', 'door_height': '2.716498927', 'door_local_x': '0.000000000', 'threshold_x': '1202.102940674', 'threshold_z': '2133.625792236', 'outward_x': '0.376385967', 'outward_z': '-0.926462953'}
PROFILE=['Le cercle des voisins conteurs de cuisine', 'Récits de cuisine', 'voisins partageant des anecdotes de repas', 'cuisine_table_double', 'recettes', 'assises', 'tasses', '78513c', 'c09a6b', '7e8356', 'ecdec1', '9b674d', 'salon']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
