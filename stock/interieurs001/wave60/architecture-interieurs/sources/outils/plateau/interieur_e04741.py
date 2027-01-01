"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04741'
SCENE='E04741'
ROW={'origin': 'E04741', 'entrance_id': '104741', 'model': 'Cite5', 'sx': '0.820555536', 'sy': '1.049727082', 'sz': '0.875862041', 'shell_width': '13.654044119', 'shell_depth': '8.968827304', 'ground_storey_height': '3.922830106', 'upper_storey_height': '3.264651226', 'storeys': '3', 'door_width': '1.854455511', 'door_height': '2.878351660', 'door_local_x': '0.000000000', 'threshold_x': '1744.293368988', 'threshold_z': '2268.552241211', 'outward_x': '-0.327052994', 'outward_z': '-0.945006000'}
PROFILE=['Salle des moulures de panneaux de halte', 'Salle des moulures de panneaux de halte', 'occupants partagent formes et lettres', 'salle_des_moulures_de_panneaux_de_halte', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:moulding:bookrest']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
