"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04506'
SCENE='E04506'
ROW={'origin': 'E04506', 'entrance_id': '104506', 'model': 'Cite1', 'sx': '0.883333353', 'sy': '1.038379550', 'sz': '0.992241358', 'shell_width': '14.698666992', 'shell_depth': '10.160551505', 'ground_storey_height': '3.880424378', 'upper_storey_height': '3.229360400', 'storeys': '3', 'door_width': '1.996333378', 'door_height': '2.847236726', 'door_local_x': '0.000000000', 'threshold_x': '4510.379161987', 'threshold_z': '2240.461088257', 'outward_x': '0.509642205', 'outward_z': '0.860386438'}
PROFILE=['Atelier des brosses de peintres de bibliothèques', 'Atelier des brosses de peintres de bibliothèques', 'occupants partagent formes et lettres', 'atelier_des_brosses_de_peintres_de_bibliothèques', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:comb:bookrest']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
