"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00914'
SCENE='E00914'
ROW={'origin': 'E00914', 'entrance_id': '100914', 'model': 'Cite6', 'sx': '1.105000010', 'sy': '1.006308556', 'sz': '1.016379306', 'shell_width': '18.387200164', 'shell_depth': '10.407724095', 'ground_storey_height': '4.056429788', 'upper_storey_height': '3.129619608', 'storeys': '2', 'door_width': '2.497300022', 'door_height': '2.759298059', 'door_local_x': '0.000000000', 'threshold_x': '3977.509925232', 'threshold_z': '1506.983514099', 'outward_x': '0.468855040', 'outward_z': '-0.883275128'}
PROFILE=['Atelier des peignes de voyage', 'Atelier des peignes de voyage', 'occupants partagent formes et souvenirs', 'atelier_des_peignes_de_voyage', 'formes', 'effets', 'souvenirs', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:comb:memorybox']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
