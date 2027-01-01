"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03534'
SCENE='E03534'
ROW={'origin': 'E03534', 'entrance_id': '103534', 'model': 'Cite2', 'sx': '0.886111106', 'sy': '0.993710577', 'sz': '0.872413778', 'shell_width': '14.744888806', 'shell_depth': '8.933517091', 'ground_storey_height': '4.005647338', 'upper_storey_height': '3.090439896', 'storeys': '2', 'door_width': '2.002611100', 'door_height': '2.724754403', 'door_local_x': '0.000000000', 'threshold_x': '1860.959219360', 'threshold_z': '2046.919938049', 'outward_x': '0.671461955', 'outward_z': '-0.741039029'}
PROFILE=['Atelier des peignes de voyage', 'Atelier des peignes de voyage', 'occupants partagent formes et souvenirs', 'atelier_des_peignes_de_voyage', 'formes', 'effets', 'souvenirs', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:comb:bottle']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
