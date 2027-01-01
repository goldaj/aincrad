"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04739'
SCENE='E04739'
ROW={'origin': 'E04739', 'entrance_id': '104739', 'model': 'Cite3', 'sx': '1.394444458', 'sy': '0.994015157', 'sz': '0.995689641', 'shell_width': '23.203555779', 'shell_depth': '10.195861919', 'ground_storey_height': '3.569508430', 'upper_storey_height': '3.091387139', 'storeys': '3', 'door_width': '3.151444475', 'door_height': '2.725589561', 'door_local_x': '0.000000000', 'threshold_x': '4751.507514038', 'threshold_z': '2267.995352478', 'outward_x': '-0.479151481', 'outward_z': '-0.877732225'}
PROFILE=['Cercle des clochettes de jeu', 'Cercle des clochettes de jeu', 'occupants partagent jetons et formes', 'cercle_des_clochettes_de_jeu', 'jetons', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:bell:top']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
