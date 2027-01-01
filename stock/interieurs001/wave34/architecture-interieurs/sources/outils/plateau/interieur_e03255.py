"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03255'
SCENE='E03255'
ROW={'origin': 'E03255', 'entrance_id': '103255', 'model': 'Cite2', 'sx': '1.146666624', 'sy': '0.970539331', 'sz': '1.233620667', 'shell_width': '19.080532629', 'shell_depth': '12.632275628', 'ground_storey_height': '3.912244045', 'upper_storey_height': '3.018377321', 'storeys': '2', 'door_width': '2.591466571', 'door_height': '2.661218847', 'door_local_x': '0.000000000', 'threshold_x': '2271.974369965', 'threshold_z': '1985.055655518', 'outward_x': '0.195432682', 'outward_z': '-0.980717119'}
PROFILE=['Maison des notes d entretien', 'Maison des notes d entretien', 'occupants partagent volumes et formes', 'maison_des_notes_d_entretien', 'volumes', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:duster:ledgeropen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
