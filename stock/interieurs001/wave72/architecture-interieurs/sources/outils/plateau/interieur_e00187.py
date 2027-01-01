"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00187'
SCENE='E00187'
ROW={'origin': 'E00187', 'entrance_id': '100187', 'model': 'Cite5', 'sx': '0.790555565', 'sy': '1.011479616', 'sz': '1.219827622', 'shell_width': '13.154844595', 'shell_depth': '12.491034850', 'ground_storey_height': '3.779899326', 'upper_storey_height': '3.145701606', 'storeys': '3', 'door_width': '1.786655576', 'door_height': '2.773477108', 'door_local_x': '0.000000000', 'threshold_x': '2294.719479065', 'threshold_z': '1291.768554688', 'outward_x': '-0.544492646', 'outward_z': '0.838765616'}
PROFILE=['Atelier des cloches à petite frise de métal', 'Atelier des cloches à petite frise de métal', 'occupants partagent formes et graphique', 'atelier_des_cloches_à_petite_frise_de_métal', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bell:moulding']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
