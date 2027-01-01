"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00695'
SCENE='E00695'
ROW={'origin': 'E00695', 'entrance_id': '100695', 'model': 'Cite10', 'sx': '1.418333374', 'sy': '0.960422635', 'sz': '0.831896579', 'shell_width': '23.601067349', 'shell_depth': '8.518620971', 'ground_storey_height': '3.871463642', 'upper_storey_height': '2.986914395', 'storeys': '2', 'door_width': '3.205433426', 'door_height': '2.633478865', 'door_local_x': '0.000000000', 'threshold_x': '2473.888401642', 'threshold_z': '1455.524463501', 'outward_x': '-0.561505827', 'outward_z': '0.827472783'}
PROFILE=['Salle des lecteurs et bougeoirs', 'Salle des lecteurs et bougeoirs', 'occupants partagent volumes et lettres', 'salle_des_lecteurs_et_bougeoirs', 'volumes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:bookrest:candlestand']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
