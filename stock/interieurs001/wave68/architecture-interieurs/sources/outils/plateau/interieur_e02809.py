"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02809'
SCENE='E02809'
ROW={'origin': 'E02809', 'entrance_id': '102809', 'model': 'Cite8', 'sx': '0.805555574', 'sy': '1.070665479', 'sz': '1.090517238', 'shell_width': '13.404444759', 'shell_depth': '11.166896522', 'ground_storey_height': '4.099578118', 'upper_storey_height': '3.329769639', 'storeys': '2', 'door_width': '1.820555598', 'door_height': '2.935764743', 'door_local_x': '0.000000000', 'threshold_x': '3771.625512085', 'threshold_z': '1898.044694824', 'outward_x': '0.366338836', 'outward_z': '-0.930481519'}
PROFILE=['Salle des releveurs de poids de reliure', 'Salle des releveurs de poids de reliure', 'occupants partagent lettres et formes', 'salle_des_releveurs_de_poids_de_reliure', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:scale:bookrest']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
