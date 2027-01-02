"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02890'
SCENE='E02890'
ROW={'origin': 'E02890', 'entrance_id': '102890', 'model': 'Cite3', 'sx': '1.048888901', 'sy': '0.947666943', 'sz': '1.233620653', 'shell_width': '17.453511313', 'shell_depth': '12.632275484', 'ground_storey_height': '3.403071993', 'upper_storey_height': '2.947244193', 'storeys': '3', 'door_width': '2.370488916', 'door_height': '2.598502758', 'door_local_x': '0.000000000', 'threshold_x': '2260.440945129', 'threshold_z': '1924.349154053', 'outward_x': '-0.489078021', 'outward_z': '0.872240041'}
PROFILE=['Foyer des toupies et carnets de tournois', 'Foyer des toupies et carnets de tournois', 'occupants partagent jetons et lettres', 'foyer_des_toupies_et_carnets_de_tournois', 'jetons', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:top:ledgeropen']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
