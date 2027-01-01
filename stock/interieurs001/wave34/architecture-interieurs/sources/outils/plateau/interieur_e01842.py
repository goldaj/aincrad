"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01842'
SCENE='E01842'
ROW={'origin': 'E01842', 'entrance_id': '101842', 'model': 'Cite5', 'sx': '1.087222247', 'sy': '1.067907929', 'sz': '1.037069012', 'shell_width': '18.091378184', 'shell_depth': '10.619586678', 'ground_storey_height': '3.990771932', 'upper_storey_height': '3.321193660', 'storeys': '3', 'door_width': '2.457122277', 'door_height': '2.928203542', 'door_local_x': '0.000000000', 'threshold_x': '2405.234081726', 'threshold_z': '1713.514542847', 'outward_x': '-0.040654962', 'outward_z': '-0.999173245'}
PROFILE=['Salle des ouvrages de tissage', 'Salle des ouvrages de tissage', 'occupants partagent textile et formes', 'salle_des_ouvrages_de_tissage', 'textile', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:loom:shuttle']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
