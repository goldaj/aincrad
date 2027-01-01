"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04315'
SCENE='E04315'
ROW={'origin': 'E04315', 'entrance_id': '104315', 'model': 'Cite1', 'sx': '1.027222225', 'sy': '1.014234662', 'sz': '1.127586193', 'shell_width': '17.092977819', 'shell_depth': '11.546482621', 'ground_storey_height': '3.790194932', 'upper_storey_height': '3.154269799', 'storeys': '3', 'door_width': '2.321522228', 'door_height': '2.781031443', 'door_local_x': '0.000000000', 'threshold_x': '1393.109931183', 'threshold_z': '2209.413190918', 'outward_x': '-0.407055492', 'outward_z': '0.913403430'}
PROFILE=['Atelier des brosses de peintres de petites salles de danse', 'Atelier des brosses de peintres de petites salles de danse', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_peintres_de_petites_salles_de_danse', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:comb:duster']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
