"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04354'
SCENE='E04354'
ROW={'origin': 'E04354', 'entrance_id': '104354', 'model': 'Cite4', 'sx': '1.336666641', 'sy': '1.067139864', 'sz': '1.002586217', 'shell_width': '22.242132907', 'shell_depth': '10.266482859', 'ground_storey_height': '4.086078539', 'upper_storey_height': '3.318804977', 'storeys': '2', 'door_width': '3.020866609', 'door_height': '2.926097507', 'door_local_x': '0.000000000', 'threshold_x': '1222.775688782', 'threshold_z': '2215.904220886', 'outward_x': '-0.400189115', 'outward_z': '0.916432579'}
PROFILE=['Atelier des chandeliers de petites salles de réunion', 'Atelier des chandeliers de petites salles de réunion', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_petites_salles_de_réunion', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:scale']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
