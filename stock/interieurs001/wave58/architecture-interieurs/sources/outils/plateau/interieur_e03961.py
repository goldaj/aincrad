"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03961'
SCENE='E03961'
ROW={'origin': 'E03961', 'entrance_id': '103961', 'model': 'Cite1', 'sx': '1.398333379', 'sy': '1.043851495', 'sz': '1.224999956', 'shell_width': '23.268267428', 'shell_depth': '12.543999548', 'ground_storey_height': '3.900873036', 'upper_storey_height': '3.246378149', 'storeys': '3', 'door_width': '3.160233437', 'door_height': '2.862240799', 'door_local_x': '0.000000000', 'threshold_x': '1257.771774750', 'threshold_z': '2147.721146851', 'outward_x': '-0.383973010', 'outward_z': '0.923344317'}
PROFILE=['Salle des moulures de panneaux de jardin', 'Salle des moulures de panneaux de jardin', 'occupants partagent formes et herbier', 'salle_des_moulures_de_panneaux_de_jardin', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:moulding:planter']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
