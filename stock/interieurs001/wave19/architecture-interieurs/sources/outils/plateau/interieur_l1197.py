"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1197'
SCENE='L1197'
ROW={'origin': 'L1197', 'entrance_id': '301197', 'model': 'Logette1', 'sx': '1.586346388', 'sy': '0.982800007', 'sz': '1.528611302', 'shell_width': '14.797439106', 'shell_depth': '9.636365650', 'ground_storey_height': '3.979357228', 'upper_storey_height': '3.254050823', 'storeys': '2', 'door_width': '2.928395432', 'door_height': '2.827515620', 'door_local_x': '-4.770143588', 'threshold_x': '2612.399100772', 'threshold_z': '4027.389770096', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des plateaux de jeu', 'Logette des plateaux de jeu', 'amis rangent jeux traditionnels sans pari', 'plateaux_jeu', 'jetons', 'effets', 'pions', '63503c', 'a48764', '927b64', 'ded9ca', '504033', 'pairedplinth:beadtray:top']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
