"""Original non-canonical reserved singleton high-ground Cite5/3; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03183'
SCENE='E03183'
ROW={'origin': 'E03183', 'entrance_id': '103183', 'model': 'Cite5', 'sx': '0.694444471', 'sy': '1.153575063', 'sz': '0.922413802', 'shell_width': '11.555556001', 'shell_depth': '9.445517334', 'ground_storey_height': '4.310910010', 'upper_storey_height': '3.587618445', 'storeys': '3', 'door_width': '1.569444505', 'door_height': '3.163102822', 'door_local_x': '0.000000000', 'threshold_x': '1109.072293596', 'threshold_z': '1973.338202209', 'outward_x': '0.019546442', 'outward_z': '-0.999808950'}
PROFILE=['Atelier des dessins de verrières civiles', 'Atelier des dessins de verrières civiles', 'occupants partagent maquette et graphique', 'atelier_des_dessins_de_verrières_civiles', 'maquette', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:modelarch:quillstand']
INDEX=37
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
