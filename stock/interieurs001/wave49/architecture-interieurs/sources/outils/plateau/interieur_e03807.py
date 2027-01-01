"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03807'
SCENE='E03807'
ROW={'origin': 'E03807', 'entrance_id': '103807', 'model': 'Cite5', 'sx': '0.692222218', 'sy': '1.069009423', 'sz': '1.081034471', 'shell_width': '11.518577712', 'shell_depth': '11.069792983', 'ground_storey_height': '3.994888215', 'upper_storey_height': '3.324619306', 'storeys': '3', 'door_width': '1.564422213', 'door_height': '2.931223839', 'door_local_x': '0.000000000', 'threshold_x': '2793.907769775', 'threshold_z': '2109.043780518', 'outward_x': '-0.643589470', 'outward_z': '-0.765370887'}
PROFILE=['Atelier des toupies des veillées', 'Atelier des toupies des veillées', 'occupants partagent jetons et formes', 'atelier_des_toupies_des_veillées', 'jetons', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:top:bell']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
