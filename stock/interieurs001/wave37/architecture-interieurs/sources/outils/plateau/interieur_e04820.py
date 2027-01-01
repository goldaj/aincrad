"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04820'
SCENE='E04820'
ROW={'origin': 'E04820', 'entrance_id': '104820', 'model': 'Cite5', 'sx': '0.973333306', 'sy': '1.097945213', 'sz': '1.143103402', 'shell_width': '16.196266216', 'shell_depth': '11.705378837', 'ground_storey_height': '4.103021262', 'upper_storey_height': '3.414609613', 'storeys': '3', 'door_width': '2.199733272', 'door_height': '3.010565775', 'door_local_x': '0.000000000', 'threshold_x': '3177.016056976', 'threshold_z': '2292.027795410', 'outward_x': '-0.323587155', 'outward_z': '0.946198369'}
PROFILE=['Maison des jeux aux toupies sculptées', 'Maison des jeux aux toupies sculptées', 'occupants partagent jetons et formes', 'maison_des_jeux_aux_toupies_sculptées', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:top:moulding']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
