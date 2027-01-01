"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01323'
SCENE='E01323'
ROW={'origin': 'E01323', 'entrance_id': '101323', 'model': 'Cite8', 'sx': '1.147222257', 'sy': '0.957089365', 'sz': '1.018103427', 'shell_width': '19.089778362', 'shell_depth': '10.425379089', 'ground_storey_height': '3.664695177', 'upper_storey_height': '2.976547924', 'storeys': '2', 'door_width': '2.592722302', 'door_height': '2.624339038', 'door_local_x': '0.000000000', 'threshold_x': '2907.736013107', 'threshold_z': '1618.208889465', 'outward_x': '0.233275647', 'outward_z': '0.972410650'}
PROFILE=['Maison des rédacteurs de chartes', 'Maison des rédacteurs de chartes', 'occupants partagent lettres et formes', 'maison_des_rédacteurs_de_chartes', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:writingcase:bookrest']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
