"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04314'
SCENE='E04314'
ROW={'origin': 'E04314', 'entrance_id': '104314', 'model': 'Cite11', 'sx': '1.021666664', 'sy': '1.002753496', 'sz': '0.843965515', 'shell_width': '17.000533289', 'shell_depth': '8.642206872', 'ground_storey_height': '3.600887805', 'upper_storey_height': '3.118563373', 'storeys': '3', 'door_width': '2.308966661', 'door_height': '2.749550086', 'door_local_x': '0.000000000', 'threshold_x': '2714.442418823', 'threshold_z': '2200.649803772', 'outward_x': '-0.642787615', 'outward_z': '-0.766044439'}
PROFILE=['Atelier des petites réparations de linge', 'Atelier des petites réparations de linge', 'occupants partagent textile et formes', 'petites_réparations_de_linge', 'textile', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:sewingbox:comb']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
