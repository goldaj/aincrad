"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00294'
SCENE='E00294'
ROW={'origin': 'E00294', 'entrance_id': '100294', 'model': 'Cite1', 'sx': '1.092222230', 'sy': '1.103732944', 'sz': '0.929310318', 'shell_width': '18.174577911', 'shell_depth': '9.516137653', 'ground_storey_height': '4.124650010', 'upper_storey_height': '3.432609454', 'storeys': '3', 'door_width': '2.468422240', 'door_height': '3.026435731', 'door_local_x': '0.000000000', 'threshold_x': '2487.454993896', 'threshold_z': '1321.987814941', 'outward_x': '0.581129147', 'outward_z': '-0.813811351'}
PROFILE=['Cabinet des flacons de marqueurs de carte', 'Cabinet des flacons de marqueurs de carte', 'occupants partagent carte et graphique', 'cabinet_des_flacons_de_marqueurs_de_carte', 'carte', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bottle:routeboard']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
