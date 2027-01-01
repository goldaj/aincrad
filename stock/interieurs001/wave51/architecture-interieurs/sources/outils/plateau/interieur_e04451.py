"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04451'
SCENE='E04451'
ROW={'origin': 'E04451', 'entrance_id': '104451', 'model': 'Cite3', 'sx': '1.219444421', 'sy': '1.091132760', 'sz': '0.938793119', 'shell_width': '20.291555159', 'shell_depth': '9.613241540', 'ground_storey_height': '3.918257741', 'upper_storey_height': '3.393422884', 'storeys': '3', 'door_width': '2.755944391', 'door_height': '2.991886028', 'door_local_x': '0.000000000', 'threshold_x': '732.756118774', 'threshold_z': '2222.779101562', 'outward_x': '0.606682356', 'outward_z': '-0.794944350'}
PROFILE=['Atelier des peignes de teinturiers', 'Atelier des peignes de teinturiers', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_teinturiers', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:comb:pigmenttray']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
