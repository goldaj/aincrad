"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02084'
SCENE='E02084'
ROW={'origin': 'E02084', 'entrance_id': '102084', 'model': 'Cite6', 'sx': '1.027222239', 'sy': '0.981041610', 'sz': '0.880172403', 'shell_width': '17.092978055', 'shell_depth': '9.012965408', 'ground_storey_height': '3.954578731', 'upper_storey_height': '3.051039408', 'storeys': '2', 'door_width': '2.321522260', 'door_height': '2.690016095', 'door_local_x': '0.000000000', 'threshold_x': '3744.047420044', 'threshold_z': '1766.386401062', 'outward_x': '0.427673419', 'outward_z': '-0.903933320'}
PROFILE=['Salle des courriers des marchands', 'Salle des courriers des marchands', 'occupants partagent lettres et volumes', 'salle_des_courriers_des_marchands', 'lettres', 'effets', 'volumes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:writingcase:ledgeropen']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
