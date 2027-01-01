"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02739'
SCENE='E02739'
ROW={'origin': 'E02739', 'entrance_id': '102739', 'model': 'Cite8', 'sx': '1.337222205', 'sy': '1.014012098', 'sz': '1.231896531', 'shell_width': '22.251377498', 'shell_depth': '12.614620473', 'ground_storey_height': '3.882652324', 'upper_storey_height': '3.153577626', 'storeys': '2', 'door_width': '3.022122184', 'door_height': '2.780421174', 'door_local_x': '0.000000000', 'threshold_x': '2029.425990143', 'threshold_z': '1885.259099121', 'outward_x': '0.276811551', 'outward_z': '-0.960924224'}
PROFILE=['Cercle des joueurs de plateau à reliefs de jardin nocturne', 'Cercle des joueurs de plateau à reliefs de jardin nocturne', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_à_reliefs_de_jardin_nocturne', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:gameboard:bottle']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
