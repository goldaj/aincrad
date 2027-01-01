"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01675'
SCENE='E01675'
ROW={'origin': 'E01675', 'entrance_id': '101675', 'model': 'Cite8', 'sx': '1.362222196', 'sy': '0.933235586', 'sz': '1.063793110', 'shell_width': '22.667377333', 'shell_depth': '10.893241449', 'ground_storey_height': '3.573359058', 'upper_storey_height': '2.902362671', 'storeys': '2', 'door_width': '3.078622162', 'door_height': '2.558931976', 'door_local_x': '0.000000000', 'threshold_x': '1737.801474609', 'threshold_z': '1692.232001648', 'outward_x': '0.529030909', 'outward_z': '0.848602555'}
PROFILE=['Foyer des préparateurs de pains aux fruits', 'Foyer des préparateurs de pains aux fruits', 'occupants partagent formes et herbier', 'foyer_des_préparateurs_de_pains_aux_fruits', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:breadboard:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
