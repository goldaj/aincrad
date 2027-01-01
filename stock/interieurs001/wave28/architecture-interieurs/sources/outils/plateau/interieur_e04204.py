"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04204'
SCENE='E04204'
ROW={'origin': 'E04204', 'entrance_id': '104204', 'model': 'Cite1', 'sx': '1.342777815', 'sy': '0.951260805', 'sz': '0.832758621', 'shell_width': '22.343822841', 'shell_depth': '8.527448275', 'ground_storey_height': '3.554861629', 'upper_storey_height': '2.958421104', 'storeys': '3', 'door_width': '3.034677862', 'door_height': '2.608357128', 'door_local_x': '0.000000000', 'threshold_x': '3896.921112976', 'threshold_z': '2188.942927551', 'outward_x': '-0.288196260', 'outward_z': '0.957571363'}
PROFILE=['Atelier des petits cadres de bois', 'Atelier des petits cadres de bois', 'occupants partagent formes et graphique', 'atelier_des_petits_cadres_de_bois', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:moulding:tilemodel']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
