"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01946'
SCENE='E01946'
ROW={'origin': 'E01946', 'entrance_id': '101946', 'model': 'Cite7', 'sx': '0.748888897', 'sy': '1.066713572', 'sz': '0.984482768', 'shell_width': '12.461511247', 'shell_depth': '10.081103546', 'ground_storey_height': '3.830568435', 'upper_storey_height': '3.317479208', 'storeys': '3', 'door_width': '1.692488907', 'door_height': '2.924928613', 'door_local_x': '0.000000000', 'threshold_x': '2756.747466888', 'threshold_z': '1739.228761292', 'outward_x': '-0.264378057', 'outward_z': '-0.964419122'}
PROFILE=['Maison des copistes de récits de voyage', 'Maison des copistes de récits de voyage', 'occupants partagent lettres et carte', 'maison_des_copistes_de_récits_de_voyage', 'lettres', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:writingcase:bridge']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
