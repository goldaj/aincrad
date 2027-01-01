"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04313'
SCENE='E04313'
ROW={'origin': 'E04313', 'entrance_id': '104313', 'model': 'Cite2', 'sx': '0.693888885', 'sy': '0.973909616', 'sz': '1.167241368', 'shell_width': '11.546311041', 'shell_depth': '11.952551607', 'ground_storey_height': '3.925829664', 'upper_storey_height': '3.028858907', 'storeys': '2', 'door_width': '1.568188879', 'door_height': '2.670460168', 'door_local_x': '0.000000000', 'threshold_x': '3890.820746155', 'threshold_z': '2209.327682495', 'outward_x': '-0.291036173', 'outward_z': '0.956712050'}
PROFILE=['Atelier des chandeliers de banquet', 'Atelier des chandeliers de banquet', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_banquet', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:breadboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
