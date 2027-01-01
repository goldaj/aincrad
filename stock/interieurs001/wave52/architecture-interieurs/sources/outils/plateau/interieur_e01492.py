"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01492'
SCENE='E01492'
ROW={'origin': 'E01492', 'entrance_id': '101492', 'model': 'Cite9', 'sx': '1.103333381', 'sy': '1.048637033', 'sz': '1.107758628', 'shell_width': '18.359467467', 'shell_depth': '11.343448352', 'ground_storey_height': '3.918756590', 'upper_storey_height': '3.261261171', 'storeys': '3', 'door_width': '2.493533442', 'door_height': '2.875362743', 'door_local_x': '0.000000000', 'threshold_x': '3625.284786072', 'threshold_z': '1656.698381348', 'outward_x': '-0.395866050', 'outward_z': '0.918308266'}
PROFILE=['Maison des sonneurs de quartier', 'Maison des sonneurs de quartier', 'occupants partagent formes et lettres', 'maison_des_sonneurs_de_quartier', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:bell:candlestand']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
