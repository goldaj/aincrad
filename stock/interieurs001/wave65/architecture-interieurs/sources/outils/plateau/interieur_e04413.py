"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04413'
SCENE='E04413'
ROW={'origin': 'E04413', 'entrance_id': '104413', 'model': 'Cite8', 'sx': '0.960555541', 'sy': '1.047758937', 'sz': '0.843965492', 'shell_width': '15.983644202', 'shell_depth': '8.642206638', 'ground_storey_height': '4.011868969', 'upper_storey_height': '3.258530294', 'storeys': '2', 'door_width': '2.170855523', 'door_height': '2.872955005', 'door_local_x': '0.000000000', 'threshold_x': '1341.648743134', 'threshold_z': '2217.193493958', 'outward_x': '0.374606594', 'outward_z': '-0.927183855'}
PROFILE=['Atelier des brosses de peintres de petites salles de fête nocturne', 'Atelier des brosses de peintres de petites salles de fête nocturne', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_peintres_de_petites_salles_de_fête_nocturne', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:comb:duster']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
