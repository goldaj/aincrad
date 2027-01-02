"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01600'
SCENE='E01600'
ROW={'origin': 'E01600', 'entrance_id': '101600', 'model': 'Cite3', 'sx': '0.971666690', 'sy': '1.066473603', 'sz': '0.895689643', 'shell_width': '16.168533727', 'shell_depth': '9.171861945', 'ground_storey_height': '3.829706709', 'upper_storey_height': '3.316732906', 'storeys': '3', 'door_width': '2.195966720', 'door_height': '2.924270620', 'door_local_x': '0.000000000', 'threshold_x': '3725.027852936', 'threshold_z': '1670.494057922', 'outward_x': '0.398589009', 'outward_z': '-0.917129654'}
PROFILE=["Bureau des pesées des formes d'outils", "Bureau des pesées des formes d'outils", 'occupants partagent formes et graphique', "bureau_des_pesées_des_formes_d'outils", 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:scale:slate']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
