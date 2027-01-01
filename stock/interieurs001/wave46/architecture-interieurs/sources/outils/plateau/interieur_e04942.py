"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04942'
SCENE='E04942'
ROW={'origin': 'E04942', 'entrance_id': '104942', 'model': 'Cite8', 'sx': '0.890555532', 'sy': '1.033017039', 'sz': '0.884482745', 'shell_width': '14.818844048', 'shell_depth': '9.057103308', 'ground_storey_height': '3.955422243', 'upper_storey_height': '3.212682992', 'storeys': '2', 'door_width': '2.012655502', 'door_height': '2.832532722', 'door_local_x': '0.000000000', 'threshold_x': '5071.612560730', 'threshold_z': '2302.789562683', 'outward_x': '0.172788713', 'outward_z': '-0.984958913'}
PROFILE=["Atelier des mesures d'objets", "Atelier des mesures d'objets", 'occupants partagent formes et graphique', "atelier_des_mesures_d'objets", 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:measure:top']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
