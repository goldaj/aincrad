"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03459'
SCENE='E03459'
ROW={'origin': 'E03459', 'entrance_id': '103459', 'model': 'Cite5', 'sx': '0.877777785', 'sy': '0.964344919', 'sz': '1.240517250', 'shell_width': '14.606222349', 'shell_depth': '12.702896642', 'ground_storey_height': '3.603756961', 'upper_storey_height': '2.999112697', 'storeys': '3', 'door_width': '1.983777795', 'door_height': '2.644233767', 'door_local_x': '0.000000000', 'threshold_x': '4522.228737030', 'threshold_z': '2040.336020508', 'outward_x': '-0.363901575', 'outward_z': '0.931437407'}
PROFILE=['Atelier des passerelles dans un carnet de modèles', 'Atelier des passerelles dans un carnet de modèles', 'occupants partagent formes et lettres', 'atelier_des_passerelles_dans_un_carnet_de_modèles', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:bridge:writingcase']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
