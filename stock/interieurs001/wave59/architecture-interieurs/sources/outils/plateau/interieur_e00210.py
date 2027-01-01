"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00210'
SCENE='E00210'
ROW={'origin': 'E00210', 'entrance_id': '100210', 'model': 'Cite7', 'sx': '1.210555568', 'sy': '1.139516234', 'sz': '1.142241407', 'shell_width': '20.143644654', 'shell_depth': '11.696552006', 'ground_storey_height': '4.092002798', 'upper_storey_height': '3.543895489', 'storeys': '3', 'door_width': '2.735855584', 'door_height': '3.124553515', 'door_local_x': '0.000000000', 'threshold_x': '2145.845392151', 'threshold_z': '1300.932341309', 'outward_x': '-0.553100789', 'outward_z': '0.833114348'}
PROFILE=['Maison des registres des prêts de lanternes', 'Maison des registres des prêts de lanternes', 'occupants partagent lettres et formes', 'maison_des_registres_des_prêts_de_lanternes', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:ledgeropen:candlestand']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
