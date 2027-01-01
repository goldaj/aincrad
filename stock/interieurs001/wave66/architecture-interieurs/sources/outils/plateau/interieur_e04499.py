"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04499'
SCENE='E04499'
ROW={'origin': 'E04499', 'entrance_id': '104499', 'model': 'Cite0', 'sx': '1.307222208', 'sy': '1.042368054', 'sz': '1.256034492', 'shell_width': '21.752177533', 'shell_depth': '12.861793193', 'ground_storey_height': '3.991227280', 'upper_storey_height': '3.241764649', 'storeys': '2', 'door_width': '2.954322189', 'door_height': '2.858173205', 'door_local_x': '0.000000000', 'threshold_x': '1731.650059204', 'threshold_z': '2228.752265625', 'outward_x': '-0.298541106', 'outward_z': '-0.954396777'}
PROFILE=['Salle des moulures de bordures de panier', 'Salle des moulures de bordures de panier', 'occupants partagent formes et graphique', 'salle_des_moulures_de_bordures_de_panier', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:moulding:braidframe']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
