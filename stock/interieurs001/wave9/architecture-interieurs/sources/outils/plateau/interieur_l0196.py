"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0196'
SCENE='L0196'
ROW={'origin': 'L0196', 'entrance_id': '300196', 'model': 'Logette0', 'sx': '1.304226398', 'sy': '0.969399989', 'sz': '1.288843513', 'shell_width': '12.165823845', 'shell_depth': '8.124869503', 'ground_storey_height': '3.925100554', 'upper_storey_height': '3.209683362', 'storeys': '3', 'door_width': '2.407601932', 'door_height': '2.788963767', 'door_local_x': '0.000000000', 'threshold_x': '2522.166015625', 'threshold_z': '3143.015803892', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette : Porte-serviettes', 'Porte-serviettes', 'artisan voisin spécialisé en porte-serviettes', 'rack', 'textile', 'réserve', 'textile', '496644', '79b570', '64537e', 'b9e3b6', '75545c', 'atelier']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
