"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04254'
SCENE='E04254'
ROW={'origin': 'E04254', 'entrance_id': '104254', 'model': 'Cite11', 'sx': '1.147222163', 'sy': '1.053524852', 'sz': '1.241379361', 'shell_width': '19.089776793', 'shell_depth': '12.711724656', 'ground_storey_height': '3.783207743', 'upper_storey_height': '3.276462289', 'storeys': '3', 'door_width': '2.592722088', 'door_height': '2.888765144', 'door_local_x': '0.000000000', 'threshold_x': '3796.334411621', 'threshold_z': '2200.567540283', 'outward_x': '-0.307688772', 'outward_z': '0.951487057'}
PROFILE=['Atelier des brosses de décorateurs de clochettes de porte', 'Atelier des brosses de décorateurs de clochettes de porte', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_décorateurs_de_clochettes_de_porte', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:comb:bell']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
