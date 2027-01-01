"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04262'
SCENE='E04262'
ROW={'origin': 'E04262', 'entrance_id': '104262', 'model': 'Cite4', 'sx': '0.877777776', 'sy': '1.077113271', 'sz': '0.852586178', 'shell_width': '14.606222194', 'shell_depth': '8.730482462', 'ground_storey_height': '4.124266714', 'upper_storey_height': '3.349822272', 'storeys': '2', 'door_width': '1.983777774', 'door_height': '2.953444588', 'door_local_x': '0.000000000', 'threshold_x': '1640.342140503', 'threshold_z': '2190.801595459', 'outward_x': '-0.304199341', 'outward_z': '-0.952608399'}
PROFILE=['Atelier des brosses de peintres de petites salles de fête', 'Atelier des brosses de peintres de petites salles de fête', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_peintres_de_petites_salles_de_fête', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:comb:shuttle']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
