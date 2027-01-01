"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03337'
SCENE='E03337'
ROW={'origin': 'E03337', 'entrance_id': '103337', 'model': 'Cite9', 'sx': '0.850000018', 'sy': '1.090578318', 'sz': '0.866379299', 'shell_width': '14.144000299', 'shell_depth': '8.871724021', 'ground_storey_height': '4.075491173', 'upper_storey_height': '3.391698568', 'storeys': '3', 'door_width': '1.921000041', 'door_height': '2.990365747', 'door_local_x': '0.000000000', 'threshold_x': '2826.047698364', 'threshold_z': '2011.547192993', 'outward_x': '0.578854282', 'outward_z': '0.815431003'}
PROFILE=['Maison des petits courriers', 'Maison des petits courriers', 'occupants partagent lettres et volumes', 'maison_des_petits_courriers', 'lettres', 'effets', 'volumes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:quillstand:ledgeropen']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
