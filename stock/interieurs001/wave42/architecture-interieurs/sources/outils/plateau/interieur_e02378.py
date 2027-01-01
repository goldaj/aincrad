"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02378'
SCENE='E02378'
ROW={'origin': 'E02378', 'entrance_id': '102378', 'model': 'Cite10', 'sx': '0.971666643', 'sy': '1.022468209', 'sz': '0.862068964', 'shell_width': '16.168532945', 'shell_depth': '8.827586193', 'ground_storey_height': '4.121569352', 'upper_storey_height': '3.179876131', 'storeys': '2', 'door_width': '2.195966614', 'door_height': '2.803607830', 'door_local_x': '0.000000000', 'threshold_x': '2442.441487160', 'threshold_z': '1829.322706299', 'outward_x': '0.097756599', 'outward_z': '0.995210353'}
PROFILE=["Atelier des fioles d'ornement", "Atelier des fioles d'ornement", 'occupants partagent formes et graphique', "atelier_des_fioles_d'ornement", 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bottle:tilemodel']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
