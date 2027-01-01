"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01177'
SCENE='E01177'
ROW={'origin': 'E01177', 'entrance_id': '101177', 'model': 'Cite5', 'sx': '1.271666708', 'sy': '1.040137410', 'sz': '1.137931071', 'shell_width': '21.160534024', 'shell_depth': '11.652414164', 'ground_storey_height': '3.886993502', 'upper_storey_height': '3.234827346', 'storeys': '3', 'door_width': '2.873966760', 'door_height': '2.852056779', 'door_local_x': '0.000000000', 'threshold_x': '4228.411970825', 'threshold_z': '1584.582744141', 'outward_x': '-0.469933784', 'outward_z': '0.882701670'}
PROFILE=['Atelier des motifs de rideaux', 'Atelier des motifs de rideaux', 'occupants partagent textile et graphique', 'atelier_des_motifs_de_rideaux', 'textile', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:weavepanel:pigmenttray']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
