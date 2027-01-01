"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01958'
SCENE='E01958'
ROW={'origin': 'E01958', 'entrance_id': '101958', 'model': 'Cite7', 'sx': '1.207222256', 'sy': '1.114602089', 'sz': '1.164655207', 'shell_width': '20.088178339', 'shell_depth': '11.926069322', 'ground_storey_height': '4.002536101', 'upper_storey_height': '3.466412497', 'storeys': '3', 'door_width': '2.728322298', 'door_height': '3.056238928', 'door_local_x': '0.000000000', 'threshold_x': '4268.365475159', 'threshold_z': '1741.103406372', 'outward_x': '0.391694858', 'outward_z': '-0.920095179'}
PROFILE=['Cercle des soirées de lecture', 'Cercle des soirées de lecture', 'occupants partagent volumes et tasses', 'cercle_des_soirées_de_lecture', 'volumes', 'effets', 'tasses', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bookrest:bottle']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
