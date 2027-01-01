"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04700'
SCENE='E04700'
ROW={'origin': 'E04700', 'entrance_id': '104700', 'model': 'Cite8', 'sx': '0.839999972', 'sy': '0.971541047', 'sz': '0.986206896', 'shell_width': '13.977599533', 'shell_depth': '10.098758617', 'ground_storey_height': '3.720030669', 'upper_storey_height': '3.021492656', 'storeys': '2', 'door_width': '1.898399937', 'door_height': '2.663965551', 'door_local_x': '0.000000000', 'threshold_x': '3399.940474243', 'threshold_z': '2270.341571350', 'outward_x': '-0.639573187', 'outward_z': '0.768730212'}
PROFILE=['Atelier des brosses de peintres de petites haltes', 'Atelier des brosses de peintres de petites haltes', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_peintres_de_petites_haltes', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:comb:shuttle']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
