"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01509'
SCENE='E01509'
ROW={'origin': 'E01509', 'entrance_id': '101509', 'model': 'Cite0', 'sx': '0.796111095', 'sy': '1.028191805', 'sz': '1.260344771', 'shell_width': '13.247288618', 'shell_depth': '12.905930451', 'ground_storey_height': '3.936946421', 'upper_storey_height': '3.197676513', 'storeys': '2', 'door_width': '1.799211074', 'door_height': '2.819301929', 'door_local_x': '0.000000000', 'threshold_x': '3678.135569458', 'threshold_z': '1660.652376709', 'outward_x': '-0.450098453', 'outward_z': '0.892978937'}
PROFILE=['Salle des lectures de cartes', 'Salle des lectures de cartes', 'occupants partagent volumes et carte', 'salle_des_lectures_de_cartes', 'volumes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:bookrest:routeboard']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
