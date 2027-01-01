"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01682'
SCENE='E01682'
ROW={'origin': 'E01682', 'entrance_id': '101682', 'model': 'Cite7', 'sx': '1.077222229', 'sy': '1.126450777', 'sz': '1.049999961', 'shell_width': '17.924977884', 'shell_depth': '10.751999600', 'ground_storey_height': '4.045084740', 'upper_storey_height': '3.503261917', 'storeys': '3', 'door_width': '2.434522237', 'door_height': '3.088728031', 'door_local_x': '0.000000000', 'threshold_x': '2133.169757996', 'threshold_z': '1693.467120056', 'outward_x': '-0.545078098', 'outward_z': '0.838385274'}
PROFILE=['Atelier des tresses de sachets', 'Atelier des tresses de sachets', 'occupants partagent formes et graphique', 'atelier_des_tresses_de_sachets', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:braidframe:seedbox']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
