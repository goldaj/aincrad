"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04611'
SCENE='E04611'
ROW={'origin': 'E04611', 'entrance_id': '104611', 'model': 'Cite11', 'sx': '1.131666676', 'sy': '1.152699351', 'sz': '0.950862061', 'shell_width': '18.830933489', 'shell_depth': '9.736827505', 'ground_storey_height': '4.139343371', 'upper_storey_height': '3.584894983', 'storeys': '3', 'door_width': '2.557566688', 'door_height': '3.160701621', 'door_local_x': '0.000000000', 'threshold_x': '4063.038039932', 'threshold_z': '2256.954360962', 'outward_x': '-0.224270752', 'outward_z': '0.974526875'}
PROFILE=['Salle des moulures de panneaux de bibliothèque', 'Salle des moulures de panneaux de bibliothèque', 'occupants partagent formes et lettres', 'salle_des_moulures_de_panneaux_de_bibliothèque', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:moulding:bookrest']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
