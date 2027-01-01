"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01207'
SCENE='E01207'
ROW={'origin': 'E01207', 'entrance_id': '101207', 'model': 'Cite1', 'sx': '1.207777770', 'sy': '0.954544961', 'sz': '0.928448247', 'shell_width': '20.097422092', 'shell_depth': '9.507310049', 'ground_storey_height': '3.567134521', 'upper_storey_height': '2.968634830', 'storeys': '3', 'door_width': '2.729577760', 'door_height': '2.617362284', 'door_local_x': '0.000000000', 'threshold_x': '1395.252226563', 'threshold_z': '1582.456262817', 'outward_x': '0.629456029', 'outward_z': '-0.777036105'}
PROFILE=['Maison des peignes et rubans', 'Maison des peignes et rubans', 'occupants partagent textile et formes', 'maison_des_peignes_et_rubans', 'textile', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:shuttle']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
