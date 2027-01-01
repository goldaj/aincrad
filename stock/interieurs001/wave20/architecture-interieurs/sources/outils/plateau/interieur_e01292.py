"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e01292'
SCENE='E01292'
ROW={'origin': 'E01292', 'entrance_id': '101292', 'model': 'Cite1', 'sx': '1.297222235', 'sy': '0.995197773', 'sz': '1.202586161', 'shell_width': '21.585777998', 'shell_depth': '12.314482292', 'ground_storey_height': '3.719054078', 'upper_storey_height': '3.095065074', 'storeys': '3', 'door_width': '2.931722252', 'door_height': '2.728832294', 'door_local_x': '0.000000000', 'threshold_x': '2453.921096191', 'threshold_z': '1601.361403809', 'outward_x': '-0.077763097', 'outward_z': '-0.996971866'}
PROFILE=['Salle du répertoire des récits', 'Salle du répertoire des récits', 'conteurs classent livres et souvenirs', 'repertoire_recits', 'volumes', 'effets', 'souvenirs', '594739', '9b826b', '65766c', 'e3dac6', '44372c', 'shelf:memorybox:bookrest']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
