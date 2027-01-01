"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00401'
SCENE='E00401'
ROW={'origin': 'E00401', 'entrance_id': '100401', 'model': 'Cite5', 'sx': '0.819999998', 'sy': '1.061899185', 'sz': '1.249999978', 'shell_width': '13.644799974', 'shell_depth': '12.799999778', 'ground_storey_height': '3.968317255', 'upper_storey_height': '3.302506466', 'storeys': '3', 'door_width': '1.853199997', 'door_height': '2.911727566', 'door_local_x': '0.000000000', 'threshold_x': '3043.115886230', 'threshold_z': '1356.590617065', 'outward_x': '-0.595944612', 'outward_z': '-0.803025541'}
PROFILE=['Maison des registres des prêts de matériel de cuisine', 'Maison des registres des prêts de matériel de cuisine', 'occupants partagent lettres et formes', 'maison_des_registres_des_prêts_de_matériel_de_cuisine', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:ledgeropen:bottle']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
