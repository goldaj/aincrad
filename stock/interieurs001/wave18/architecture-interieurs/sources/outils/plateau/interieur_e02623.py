"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e02623'
SCENE='E02623'
ROW={'origin': 'E02623', 'entrance_id': '102623', 'model': 'Cite10', 'sx': '0.999999992', 'sy': '1.032559514', 'sz': '0.977586196', 'shell_width': '16.639999869', 'shell_depth': '10.010482652', 'ground_storey_height': '4.162247401', 'upper_storey_height': '3.211260089', 'storeys': '2', 'door_width': '2.259999982', 'door_height': '2.831278188', 'door_local_x': '0.000000000', 'threshold_x': '2714.609751587', 'threshold_z': '1866.693667908', 'outward_x': '-0.599442785', 'outward_z': '-0.800417608'}
PROFILE=['Atelier de la lecture partagée', 'Atelier de la lecture partagée', 'familles prêtent livres et notes', 'lecture_partagee', 'volumes', 'effets', 'lettres', '594739', '9b826b', '65766c', 'e8e0d2', '44372c', 'shelf:bookrest:memorybox']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
