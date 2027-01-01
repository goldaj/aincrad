"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01321'
SCENE='E01321'
ROW={'origin': 'E01321', 'entrance_id': '101321', 'model': 'Cite7', 'sx': '1.288333311', 'sy': '1.105335712', 'sz': '0.866379288', 'shell_width': '21.437866294', 'shell_depth': '8.871723904', 'ground_storey_height': '3.969260543', 'upper_storey_height': '3.437594066', 'storeys': '3', 'door_width': '2.911633283', 'door_height': '3.030830523', 'door_local_x': '0.000000000', 'threshold_x': '1788.096928406', 'threshold_z': '1616.855416260', 'outward_x': '0.461438966', 'outward_z': '0.887171957'}
PROFILE=["Atelier des petits cadres d'étude", "Atelier des petits cadres d'étude", 'occupants partagent formes et lettres', "atelier_des_petits_cadres_d'étude", 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:moulding:bookrest']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
