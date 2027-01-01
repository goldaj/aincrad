"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00812'
SCENE='E00812'
ROW={'origin': 'E00812', 'entrance_id': '100812', 'model': 'Cite7', 'sx': '1.441666678', 'sy': '1.017922044', 'sz': '1.106896578', 'shell_width': '23.989333523', 'shell_depth': '11.334620959', 'ground_storey_height': '3.655358059', 'upper_storey_height': '3.165737556', 'storeys': '3', 'door_width': '3.258166692', 'door_height': '2.791142244', 'door_local_x': '0.000000000', 'threshold_x': '2682.435611572', 'threshold_z': '1480.479861450', 'outward_x': '-0.505431494', 'outward_z': '-0.862866737'}
PROFILE=['Salle des outils de jardin', 'Salle des outils de jardin', 'occupants partagent herbier et formes', 'salle_des_outils_de_jardin', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:rake:herbariumopen']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
