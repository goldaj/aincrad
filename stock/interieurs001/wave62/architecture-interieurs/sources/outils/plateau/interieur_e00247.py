"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00247'
SCENE='E00247'
ROW={'origin': 'E00247', 'entrance_id': '100247', 'model': 'Cite4', 'sx': '0.937222222', 'sy': '0.961443961', 'sz': '1.133620695', 'shell_width': '15.595377781', 'shell_depth': '11.608275920', 'ground_storey_height': '3.681368925', 'upper_storey_height': '2.990090718', 'storeys': '2', 'door_width': '2.118122223', 'door_height': '2.636279340', 'door_local_x': '0.000000000', 'threshold_x': '2371.612857666', 'threshold_z': '1314.335168152', 'outward_x': '-0.497428238', 'outward_z': '0.867505129'}
PROFILE=['Maison des registres des prêts de matériel de veille', 'Maison des registres des prêts de matériel de veille', 'occupants partagent lettres et formes', 'maison_des_registres_des_prêts_de_matériel_de_veille', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:ledgeropen:candlestand']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
