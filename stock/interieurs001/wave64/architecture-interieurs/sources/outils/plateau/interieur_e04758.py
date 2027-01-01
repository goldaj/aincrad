"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04758'
SCENE='E04758'
ROW={'origin': 'E04758', 'entrance_id': '104758', 'model': 'Cite9', 'sx': '1.109444460', 'sy': '1.028400421', 'sz': '1.055172409', 'shell_width': '18.461155818', 'shell_depth': '10.804965466', 'ground_storey_height': '3.843132374', 'upper_storey_height': '3.198325310', 'storeys': '3', 'door_width': '2.507344480', 'door_height': '2.819873955', 'door_local_x': '0.000000000', 'threshold_x': '616.080521851', 'threshold_z': '2271.774353333', 'outward_x': '0.562804914', 'outward_z': '-0.826589758'}
PROFILE=['Atelier des brosses de peintres de petites salles de printemps', 'Atelier des brosses de peintres de petites salles de printemps', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_peintres_de_petites_salles_de_printemps', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:comb:duster']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
