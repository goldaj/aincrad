"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00403'
SCENE='E00403'
ROW={'origin': 'E00403', 'entrance_id': '100403', 'model': 'Cite3', 'sx': '0.741666671', 'sy': '1.113505721', 'sz': '0.859482747', 'shell_width': '12.341333398', 'shell_depth': '8.801103330', 'ground_storey_height': '3.998599044', 'upper_storey_height': '3.463002793', 'storeys': '3', 'door_width': '1.676166675', 'door_height': '3.053232687', 'door_local_x': '0.000000000', 'threshold_x': '1842.705840454', 'threshold_z': '1359.507665710', 'outward_x': '-0.544053407', 'outward_z': '-0.839050589'}
PROFILE=['Cercle des lecteurs de contes de fêtes de marché', 'Cercle des lecteurs de contes de fêtes de marché', 'occupants partagent lettres et formes', 'cercle_des_lecteurs_de_contes_de_fêtes_de_marché', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:bookrest:writingcase']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
