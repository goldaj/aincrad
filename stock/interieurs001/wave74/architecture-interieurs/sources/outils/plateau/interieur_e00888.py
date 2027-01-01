"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00888'
SCENE='E00888'
ROW={'origin': 'E00888', 'entrance_id': '100888', 'model': 'Cite5', 'sx': '1.189444429', 'sy': '1.038287163', 'sz': '0.893965486', 'shell_width': '19.792355295', 'shell_depth': '9.154206578', 'ground_storey_height': '3.880079127', 'upper_storey_height': '3.229073076', 'storeys': '3', 'door_width': '2.688144409', 'door_height': '2.846983400', 'door_local_x': '0.000000000', 'threshold_x': '1543.978601990', 'threshold_z': '1502.172116394', 'outward_x': '-0.601117850', 'outward_z': '-0.799160391'}
PROFILE=['Cabinet des études de poids sur ardoises', 'Cabinet des études de poids sur ardoises', 'occupants partagent formes et graphique', 'cabinet_des_études_de_poids_sur_ardoises', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:scale:slate']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
