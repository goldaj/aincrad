"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00446'
SCENE='E00446'
ROW={'origin': 'E00446', 'entrance_id': '100446', 'model': 'Cite0', 'sx': '1.329444438', 'sy': '1.079007268', 'sz': '1.047413805', 'shell_width': '22.121955448', 'shell_depth': '10.725517365', 'ground_storey_height': '4.131518829', 'upper_storey_height': '3.355712603', 'storeys': '2', 'door_width': '3.004544430', 'door_height': '2.958637929', 'door_local_x': '0.000000000', 'threshold_x': '2167.135243835', 'threshold_z': '1372.416607056', 'outward_x': '0.573433470', 'outward_z': '-0.819252132'}
PROFILE=['Cercle des lecteurs de contes de fêtes de quartier', 'Cercle des lecteurs de contes de fêtes de quartier', 'occupants partagent lettres et formes', 'cercle_des_lecteurs_de_contes_de_fêtes_de_quartier', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:bookrest:writingcase']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
