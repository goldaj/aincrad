"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00339'
SCENE='E00339'
ROW={'origin': 'E00339', 'entrance_id': '100339', 'model': 'Cite8', 'sx': '0.884444450', 'sy': '1.007055879', 'sz': '0.848275881', 'shell_width': '14.717155646', 'shell_depth': '8.686345020', 'ground_storey_height': '3.856016959', 'upper_storey_height': '3.131943783', 'storeys': '2', 'door_width': '1.998844457', 'door_height': '2.761347219', 'door_local_x': '0.000000000', 'threshold_x': '3527.342847939', 'threshold_z': '1347.542240906', 'outward_x': '-0.119097156', 'outward_z': '0.992882605'}
PROFILE=['Atelier des modèles de cheminées', 'Atelier des modèles de cheminées', 'occupants partagent formes et graphique', 'atelier_des_modèles_de_cheminées', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:modelarch:pigmenttray']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
