"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04257'
SCENE='E04257'
ROW={'origin': 'E04257', 'entrance_id': '104257', 'model': 'Cite6', 'sx': '1.100555549', 'sy': '1.028631568', 'sz': '0.886206895', 'shell_width': '18.313244327', 'shell_depth': '9.074758609', 'ground_storey_height': '4.146413850', 'upper_storey_height': '3.199044176', 'storeys': '2', 'door_width': '2.487255540', 'door_height': '2.820507759', 'door_local_x': '0.000000000', 'threshold_x': '2385.159625549', 'threshold_z': '2198.271112671', 'outward_x': '-0.608345968', 'outward_z': '0.793671962'}
PROFILE=['Atelier des maquettes de poutres', 'Atelier des maquettes de poutres', 'occupants partagent maquette et plans', 'atelier_des_maquettes_de_poutres', 'maquette', 'effets', 'plans', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bridge:scale']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
