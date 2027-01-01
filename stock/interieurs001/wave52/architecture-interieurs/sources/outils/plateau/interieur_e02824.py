"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02824'
SCENE='E02824'
ROW={'origin': 'E02824', 'entrance_id': '102824', 'model': 'Cite1', 'sx': '1.022222253', 'sy': '0.952331603', 'sz': '1.084482771', 'shell_width': '17.009778282', 'shell_depth': '11.105103579', 'ground_storey_height': '3.558863199', 'upper_storey_height': '2.961751284', 'storeys': '3', 'door_width': '2.310222291', 'door_height': '2.611293254', 'door_local_x': '0.000000000', 'threshold_x': '3568.351454926', 'threshold_z': '1911.744058228', 'outward_x': '0.187552746', 'outward_z': '0.982254533'}
PROFILE=['Bureau des notes de veille', 'Bureau des notes de veille', 'occupants partagent lettres et formes', 'bureau_des_notes_de_veille', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:quillstand:bell']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
