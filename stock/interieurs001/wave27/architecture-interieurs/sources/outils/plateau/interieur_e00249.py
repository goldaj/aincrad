"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00249'
SCENE='E00249'
ROW={'origin': 'E00249', 'entrance_id': '100249', 'model': 'Cite9', 'sx': '1.274444497', 'sy': '1.013178825', 'sz': '1.175000031', 'shell_width': '21.206756438', 'shell_depth': '12.032000322', 'ground_storey_height': '3.786249270', 'upper_storey_height': '3.150986147', 'storeys': '3', 'door_width': '2.880244564', 'door_height': '2.778136339', 'door_local_x': '0.000000000', 'threshold_x': '3650.377467117', 'threshold_z': '1305.239485474', 'outward_x': '0.177428271', 'outward_z': '-0.984133735'}
PROFILE=['Cercle des organisateurs de petites pesées', 'Cercle des organisateurs de petites pesées', 'occupants partagent formes et volumes', 'organisateurs_de_petites_pesées', 'formes', 'effets', 'volumes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:scale:ledgeropen']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
