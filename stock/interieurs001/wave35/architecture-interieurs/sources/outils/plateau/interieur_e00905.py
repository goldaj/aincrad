"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00905'
SCENE='E00905'
ROW={'origin': 'E00905', 'entrance_id': '100905', 'model': 'Cite8', 'sx': '1.439444494', 'sy': '1.050397873', 'sz': '1.123275885', 'shell_width': '23.952356373', 'shell_depth': '11.502345062', 'ground_storey_height': '4.021973455', 'upper_storey_height': '3.266737385', 'storeys': '2', 'door_width': '3.253144555', 'door_height': '2.880190968', 'door_local_x': '0.000000000', 'threshold_x': '3670.207561569', 'threshold_z': '1504.542459106', 'outward_x': '0.159536596', 'outward_z': '-0.987192015'}
PROFILE=['Atelier des maquettes de portes', 'Atelier des maquettes de portes', 'occupants partagent maquette et plans', 'atelier_des_maquettes_de_portes', 'maquette', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:modelarch:candlestand']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
