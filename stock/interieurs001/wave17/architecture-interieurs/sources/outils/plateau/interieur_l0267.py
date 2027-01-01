"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0267'
SCENE='L0267'
ROW={'origin': 'L0267', 'entrance_id': '300267', 'model': 'Logette4', 'sx': '1.253497341', 'sy': '0.985400021', 'sz': '1.308787270', 'shell_width': '11.692623198', 'shell_depth': '8.250594952', 'ground_storey_height': '3.989884685', 'upper_storey_height': '3.262659470', 'storeys': '3', 'door_width': '2.313956092', 'door_height': '2.834995861', 'door_local_x': '0.000000000', 'threshold_x': '3445.780778702', 'threshold_z': '3733.656007790', 'outward_x': '0.148845192', 'outward_z': '-0.988860510'}
PROFILE=['Logette des attaches de textile', 'Logette des attaches de textile', 'habitant répare petits liens et rubans', 'textile_fasten', 'textile', 'effets', 'cordes', '735741', 'b18b5f', '627e78', 'e5dcc9', '59422f', 'bench:shuttle:rings']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
