"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01165'
SCENE='E01165'
ROW={'origin': 'E01165', 'entrance_id': '101165', 'model': 'Cite11', 'sx': '1.037777763', 'sy': '1.124861956', 'sz': '1.123275872', 'shell_width': '17.268621970', 'shell_depth': '11.502344934', 'ground_storey_height': '4.039379283', 'upper_storey_height': '3.498320682', 'storeys': '3', 'door_width': '2.345377744', 'door_height': '3.084371482', 'door_local_x': '0.000000000', 'threshold_x': '2038.576554565', 'threshold_z': '1580.726138306', 'outward_x': '-0.501359723', 'outward_z': '0.865238943'}
PROFILE=['Cabinet des peignes de jardin à motifs de feuilles', 'Cabinet des peignes de jardin à motifs de feuilles', 'occupants partagent formes et herbier', 'cabinet_des_peignes_de_jardin_à_motifs_de_feuilles', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:comb:planter']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
