"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01210'
SCENE='E01210'
ROW={'origin': 'E01210', 'entrance_id': '101210', 'model': 'Cite11', 'sx': '0.876111086', 'sy': '1.129030466', 'sz': '0.851724117', 'shell_width': '14.578488464', 'shell_depth': '8.721654955', 'ground_storey_height': '4.054348404', 'upper_storey_height': '3.511284750', 'storeys': '3', 'door_width': '1.980011053', 'door_height': '3.095801538', 'door_local_x': '0.000000000', 'threshold_x': '3749.957669983', 'threshold_z': '1582.954985657', 'outward_x': '0.538329604', 'outward_z': '-0.842734381'}
PROFILE=['Bureau des pesées des carnets et fournitures', 'Bureau des pesées des carnets et fournitures', 'occupants partagent lettres et formes', 'bureau_des_pesées_des_carnets_et_fournitures', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:writingcase:scale']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
