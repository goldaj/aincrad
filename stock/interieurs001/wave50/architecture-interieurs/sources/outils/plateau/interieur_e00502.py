"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00502'
SCENE='E00502'
ROW={'origin': 'E00502', 'entrance_id': '100502', 'model': 'Cite7', 'sx': '0.836666659', 'sy': '1.040141940', 'sz': '0.863793081', 'shell_width': '13.922133212', 'shell_depth': '8.845241145', 'ground_storey_height': '3.735149707', 'upper_storey_height': '3.234841434', 'storeys': '3', 'door_width': '1.890866650', 'door_height': '2.852069200', 'door_local_x': '0.000000000', 'threshold_x': '3035.535127869', 'threshold_z': '1390.632878723', 'outward_x': '-0.600280662', 'outward_z': '-0.799789426'}
PROFILE=['Foyer des copistes de contrats', 'Foyer des copistes de contrats', 'occupants partagent lettres et formes', 'foyer_des_copistes_de_contrats', 'lettres', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:ledgeropen:bell']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
