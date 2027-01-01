"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04390'
SCENE='E04390'
ROW={'origin': 'E04390', 'entrance_id': '104390', 'model': 'Cite8', 'sx': '1.243333328', 'sy': '1.084952712', 'sz': '1.086206870', 'shell_width': '20.689066577', 'shell_depth': '11.122758349', 'ground_storey_height': '4.154283934', 'upper_storey_height': '3.374202935', 'storeys': '2', 'door_width': '2.809933321', 'door_height': '2.974940336', 'door_local_x': '0.000000000', 'threshold_x': '2735.451501160', 'threshold_z': '2221.288568726', 'outward_x': '0.618819803', 'outward_z': '0.785532973'}
PROFILE=['Atelier des brosses de décorateurs de clochettes', 'Atelier des brosses de décorateurs de clochettes', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_décorateurs_de_clochettes', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:comb:bell']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
