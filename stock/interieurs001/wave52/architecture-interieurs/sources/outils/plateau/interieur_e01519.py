"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01519'
SCENE='E01519'
ROW={'origin': 'E01519', 'entrance_id': '101519', 'model': 'Cite0', 'sx': '1.223333383', 'sy': '0.949630380', 'sz': '1.244827572', 'shell_width': '20.356267496', 'shell_depth': '12.747034339', 'ground_storey_height': '3.636134724', 'upper_storey_height': '2.953350481', 'storeys': '2', 'door_width': '2.764733446', 'door_height': '2.603886501', 'door_local_x': '0.000000000', 'threshold_x': '3419.159847870', 'threshold_z': '1651.994845581', 'outward_x': '-0.183608223', 'outward_z': '-0.982999502'}
PROFILE=['Atelier des tapis de siège', 'Atelier des tapis de siège', 'occupants partagent formes et graphique', 'atelier_des_tapis_de_siège', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:weavepanel:loom']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
