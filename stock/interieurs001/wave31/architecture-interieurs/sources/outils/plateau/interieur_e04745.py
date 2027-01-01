"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04745'
SCENE='E04745'
ROW={'origin': 'E04745', 'entrance_id': '104745', 'model': 'Cite11', 'sx': '1.301111121', 'sy': '1.048114896', 'sz': '1.150000028', 'shell_width': '21.650489051', 'shell_depth': '11.776000282', 'ground_storey_height': '3.763780591', 'upper_storey_height': '3.259637326', 'storeys': '3', 'door_width': '2.940511133', 'door_height': '2.873931044', 'door_local_x': '0.000000000', 'threshold_x': '4533.603497925', 'threshold_z': '2279.236015625', 'outward_x': '0.523688548', 'outward_z': '0.851909798'}
PROFILE=['Maison des poteries de cuisine', 'Maison des poteries de cuisine', 'occupants partagent tasses et formes', 'maison_des_poteries_de_cuisine', 'tasses', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:bottle:scale']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
