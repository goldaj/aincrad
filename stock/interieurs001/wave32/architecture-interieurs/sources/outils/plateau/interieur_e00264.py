"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00264'
SCENE='E00264'
ROW={'origin': 'E00264', 'entrance_id': '100264', 'model': 'Cite7', 'sx': '1.052222260', 'sy': '1.038095593', 'sz': '1.050862090', 'shell_width': '17.508978413', 'shell_depth': '10.760827797', 'ground_storey_height': '3.727801276', 'upper_storey_height': '3.228477296', 'storeys': '3', 'door_width': '2.378022308', 'door_height': '2.846458117', 'door_local_x': '0.000000000', 'threshold_x': '2987.194544983', 'threshold_z': '1321.333122559', 'outward_x': '0.547271110', 'outward_z': '0.836955394'}
PROFILE=['Salle des apprentis jardiniers', 'Salle des apprentis jardiniers', 'occupants partagent herbier et formes', 'salle_des_apprentis_jardiniers', 'herbier', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:rake:gardenlabel']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
