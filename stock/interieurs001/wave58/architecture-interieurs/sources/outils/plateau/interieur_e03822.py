"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03822'
SCENE='E03822'
ROW={'origin': 'E03822', 'entrance_id': '103822', 'model': 'Cite8', 'sx': '0.789444437', 'sy': '1.055856943', 'sz': '0.907758613', 'shell_width': '13.136355435', 'shell_depth': '9.295448198', 'ground_storey_height': '4.042876235', 'upper_storey_height': '3.283715093', 'storeys': '2', 'door_width': '1.784144428', 'door_height': '2.895159738', 'door_local_x': '0.000000000', 'threshold_x': '2903.687345886', 'threshold_z': '2113.308513184', 'outward_x': '-0.615936519', 'outward_z': '-0.787795788'}
PROFILE=['Atelier des brosses de peintres de fenêtres', 'Atelier des brosses de peintres de fenêtres', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_peintres_de_fenêtres', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:comb:tilemodel']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
