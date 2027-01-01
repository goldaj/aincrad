"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03434'
SCENE='E03434'
ROW={'origin': 'E03434', 'entrance_id': '103434', 'model': 'Cite9', 'sx': '0.721666675', 'sy': '1.081739187', 'sz': '0.987068954', 'shell_width': '12.008533469', 'shell_depth': '10.107586089', 'ground_storey_height': '4.042459343', 'upper_storey_height': '3.364208872', 'storeys': '3', 'door_width': '1.630966685', 'door_height': '2.966128851', 'door_local_x': '0.000000000', 'threshold_x': '865.696743469', 'threshold_z': '2024.137459106', 'outward_x': '-0.578427267', 'outward_z': '-0.815733962'}
PROFILE=['Atelier des supports de notices de jeux', 'Atelier des supports de notices de jeux', 'occupants partagent lettres et jetons', 'atelier_des_supports_de_notices_de_jeux', 'lettres', 'effets', 'jetons', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:rack:gameboard']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
