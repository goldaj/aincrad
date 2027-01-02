"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04531'
SCENE='E04531'
ROW={'origin': 'E04531', 'entrance_id': '104531', 'model': 'Cite7', 'sx': '0.707777784', 'sy': '1.157696009', 'sz': '0.909482787', 'shell_width': '11.777422328', 'shell_depth': '9.313103735', 'ground_storey_height': '4.157286367', 'upper_storey_height': '3.600434587', 'storeys': '3', 'door_width': '1.599577792', 'door_height': '3.174402456', 'door_local_x': '0.000000000', 'threshold_x': '4777.568298492', 'threshold_z': '2243.827026672', 'outward_x': '0.450565930', 'outward_z': '0.892743156'}
PROFILE=['Cabinet des flacons de nettoyage', 'Cabinet des flacons de nettoyage', 'occupants partagent effets et formes', 'cabinet_des_flacons_de_nettoyage', 'effets', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:bottle:duster']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
