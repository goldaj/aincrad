"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03422'
SCENE='E03422'
ROW={'origin': 'E03422', 'entrance_id': '103422', 'model': 'Cite3', 'sx': '1.276666637', 'sy': '0.953620136', 'sz': '1.150862096', 'shell_width': '21.243732834', 'shell_depth': '11.784827861', 'ground_storey_height': '3.424449908', 'upper_storey_height': '2.965758622', 'storeys': '3', 'door_width': '2.885266599', 'door_height': '2.614826412', 'door_local_x': '0.000000000', 'threshold_x': '2615.941018982', 'threshold_z': '2020.292730408', 'outward_x': '-0.648119897', 'outward_z': '-0.761538311'}
PROFILE=['Atelier des mesures de consoles de salle de danse de fête', 'Atelier des mesures de consoles de salle de danse de fête', 'occupants partagent formes et lettres', 'atelier_des_mesures_de_consoles_de_salle_de_danse_de_fête', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:measure:breadboard']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
