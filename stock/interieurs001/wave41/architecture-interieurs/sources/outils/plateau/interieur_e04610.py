"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04610'
SCENE='E04610'
ROW={'origin': 'E04610', 'entrance_id': '104610', 'model': 'Cite2', 'sx': '0.754999990', 'sy': '0.976881921', 'sz': '1.107758629', 'shell_width': '12.563199833', 'shell_depth': '11.343448365', 'ground_storey_height': '3.937811025', 'upper_storey_height': '3.038102775', 'storeys': '2', 'door_width': '1.706299977', 'door_height': '2.678610228', 'door_local_x': '0.000000000', 'threshold_x': '3617.753436584', 'threshold_z': '2247.098408813', 'outward_x': '-0.464842065', 'outward_z': '-0.885393616'}
PROFILE=['Salle des cartes de réunion', 'Salle des cartes de réunion', 'occupants partagent carte et lettres', 'salle_des_cartes_de_réunion', 'carte', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:routeboard:quillstand']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
