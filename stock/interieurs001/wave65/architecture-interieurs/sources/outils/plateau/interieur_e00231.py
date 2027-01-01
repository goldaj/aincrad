"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00231'
SCENE='E00231'
ROW={'origin': 'E00231', 'entrance_id': '100231', 'model': 'Cite0', 'sx': '0.857222228', 'sy': '1.055329919', 'sz': '0.920689652', 'shell_width': '14.264177880', 'shell_depth': '9.427862037', 'ground_storey_height': '4.040858259', 'upper_storey_height': '3.282076048', 'storeys': '2', 'door_width': '1.937322236', 'door_height': '2.893714638', 'door_local_x': '0.000000000', 'threshold_x': '2964.455698242', 'threshold_z': '1301.089360046', 'outward_x': '-0.614009684', 'outward_z': '-0.789298491'}
PROFILE=['Cercle des lecteurs de contes de fêtes de printemps', 'Cercle des lecteurs de contes de fêtes de printemps', 'occupants partagent lettres et formes', 'cercle_des_lecteurs_de_contes_de_fêtes_de_printemps', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:bookrest:breadboard']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
