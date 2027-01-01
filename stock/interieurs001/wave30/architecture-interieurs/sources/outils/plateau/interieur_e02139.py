"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02139'
SCENE='E02139'
ROW={'origin': 'E02139', 'entrance_id': '102139', 'model': 'Cite5', 'sx': '1.059444421', 'sy': '1.113155127', 'sz': '0.961206872', 'shell_width': '17.629155173', 'shell_depth': '9.842758367', 'ground_storey_height': '4.159860708', 'upper_storey_height': '3.461912444', 'storeys': '3', 'door_width': '2.394344393', 'door_height': '3.052271357', 'door_local_x': '0.000000000', 'threshold_x': '1706.245808411', 'threshold_z': '1784.782435303', 'outward_x': '0.470549938', 'outward_z': '0.882373365'}
PROFILE=['Salle des recettes de famille', 'Salle des recettes de famille', 'occupants partagent tasses et volumes', 'salle_des_recettes_de_famille', 'tasses', 'effets', 'volumes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:breadboard:bookrest']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
