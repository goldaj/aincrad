"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01690'
SCENE='E01690'
ROW={'origin': 'E01690', 'entrance_id': '101690', 'model': 'Cite4', 'sx': '1.354444486', 'sy': '0.954456210', 'sz': '0.987931053', 'shell_width': '22.537956244', 'shell_depth': '10.116413983', 'ground_storey_height': '3.654612829', 'upper_storey_height': '2.968358814', 'storeys': '2', 'door_width': '3.061044538', 'door_height': '2.617118928', 'door_local_x': '0.000000000', 'threshold_x': '3622.402082062', 'threshold_z': '1686.862387390', 'outward_x': '0.425463423', 'outward_z': '-0.904975622'}
PROFILE=['Atelier des cahiers de notes du jardin', 'Atelier des cahiers de notes du jardin', 'occupants partagent volumes et herbier', 'cahiers_de_notes_du_jardin', 'volumes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:ledgeropen:herbariumopen']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
