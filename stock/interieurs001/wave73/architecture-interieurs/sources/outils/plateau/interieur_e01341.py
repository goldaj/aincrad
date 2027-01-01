"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01341'
SCENE='E01341'
ROW={'origin': 'E01341', 'entrance_id': '101341', 'model': 'Cite5', 'sx': '0.897222224', 'sy': '1.092865944', 'sz': '0.915517253', 'shell_width': '14.929777805', 'shell_depth': '9.374896671', 'ground_storey_height': '4.084040032', 'upper_storey_height': '3.398813086', 'storeys': '3', 'door_width': '2.027722226', 'door_height': '2.996638418', 'door_local_x': '0.000000000', 'threshold_x': '1972.732961731', 'threshold_z': '1621.747988586', 'outward_x': '-0.522052041', 'outward_z': '0.852913633'}
PROFILE=['Atelier des cloches de la halle de couture', 'Atelier des cloches de la halle de couture', 'occupants partagent formes et effets', 'atelier_des_cloches_de_la_halle_de_couture', 'formes', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bell:weavepanel']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
