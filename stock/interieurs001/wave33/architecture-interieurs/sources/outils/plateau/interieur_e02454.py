"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02454'
SCENE='E02454'
ROW={'origin': 'E02454', 'entrance_id': '102454', 'model': 'Cite0', 'sx': '1.290555569', 'sy': '1.082052112', 'sz': '0.909482777', 'shell_width': '21.474844674', 'shell_depth': '9.313103637', 'ground_storey_height': '4.143177535', 'upper_storey_height': '3.365182067', 'storeys': '2', 'door_width': '2.916655587', 'door_height': '2.966986890', 'door_local_x': '0.000000000', 'threshold_x': '2297.835391846', 'threshold_z': '1833.234102783', 'outward_x': '0.563814369', 'outward_z': '-0.825901542'}
PROFILE=['Cercle des notes de jardins', 'Cercle des notes de jardins', 'occupants partagent volumes et herbier', 'cercle_des_notes_de_jardins', 'volumes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:ledgeropen:planter']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
