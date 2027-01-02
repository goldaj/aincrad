"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00230'
SCENE='E00230'
ROW={'origin': 'E00230', 'entrance_id': '100230', 'model': 'Cite9', 'sx': '1.415000059', 'sy': '1.043777704', 'sz': '1.257758574', 'shell_width': '23.545600990', 'shell_depth': '12.879447795', 'ground_storey_height': '3.900597281', 'upper_storey_height': '3.246148660', 'storeys': '3', 'door_width': '3.197900134', 'door_height': '2.862038465', 'door_local_x': '0.000000000', 'threshold_x': '3071.456651917', 'threshold_z': '1299.114310303', 'outward_x': '-0.584391293', 'outward_z': '-0.811472006'}
PROFILE=['Cabinet des étalons de sonnerie', 'Cabinet des étalons de sonnerie', 'occupants partagent formes et lettres', 'cabinet_des_étalons_de_sonnerie', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bell:measure']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
