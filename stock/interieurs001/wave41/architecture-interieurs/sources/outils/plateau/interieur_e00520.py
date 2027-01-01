"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00520'
SCENE='E00520'
ROW={'origin': 'E00520', 'entrance_id': '100520', 'model': 'Cite8', 'sx': '0.733333316', 'sy': '1.027992010', 'sz': '0.888793118', 'shell_width': '12.202666370', 'shell_depth': '9.101241525', 'ground_storey_height': '3.936181407', 'upper_storey_height': '3.197055151', 'storeys': '2', 'door_width': '1.657333293', 'door_height': '2.818754092', 'door_local_x': '0.000000000', 'threshold_x': '3475.288338013', 'threshold_z': '1403.768209229', 'outward_x': '-0.582690497', 'outward_z': '0.812694152'}
PROFILE=['Maison des comptables de farine', 'Maison des comptables de farine', 'occupants partagent lettres et formes', 'maison_des_comptables_de_farine', 'lettres', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:scale:ledgeropen']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
