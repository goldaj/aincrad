"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04469'
SCENE='E04469'
ROW={'origin': 'E04469', 'entrance_id': '104469', 'model': 'Cite6', 'sx': '1.324444450', 'sy': '0.966317236', 'sz': '0.958620666', 'shell_width': '22.038755652', 'shell_depth': '9.816275616', 'ground_storey_height': '3.895224780', 'upper_storey_height': '3.005246605', 'storeys': '2', 'door_width': '2.993244458', 'door_height': '2.649641862', 'door_local_x': '0.000000000', 'threshold_x': '4994.975954285', 'threshold_z': '2233.221911316', 'outward_x': '0.685818340', 'outward_z': '0.727772770'}
PROFILE=['Maison des notes et petits jeux', 'Maison des notes et petits jeux', 'foyer conserve carnets et jeux sans pari', 'notes_petits_jeux', 'volumes', 'effets', 'jetons', '63503c', 'a48764', '8b6656', 'e8e0d2', '504033', 'pairedplinth:ledgeropen:gameboard']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
