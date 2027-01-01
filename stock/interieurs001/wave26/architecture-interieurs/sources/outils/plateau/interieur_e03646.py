"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03646'
SCENE='E03646'
ROW={'origin': 'E03646', 'entrance_id': '103646', 'model': 'Cite1', 'sx': '1.000555563', 'sy': '1.029451966', 'sz': '1.036206873', 'shell_width': '16.649244566', 'shell_depth': '10.610758379', 'ground_storey_height': '3.847061998', 'upper_storey_height': '3.201595615', 'storeys': '3', 'door_width': '2.261255572', 'door_height': '2.822757292', 'door_local_x': '0.000000000', 'threshold_x': '2454.262343140', 'threshold_z': '2075.954038391', 'outward_x': '-0.604599098', 'outward_z': '-0.796529931'}
PROFILE=['Atelier des notes de dimensions civiques', 'Atelier des notes de dimensions civiques', 'occupants partagent plans et volumes', 'notes_de_dimensions_civiques', 'plans', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:measure:ledgeropen']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
