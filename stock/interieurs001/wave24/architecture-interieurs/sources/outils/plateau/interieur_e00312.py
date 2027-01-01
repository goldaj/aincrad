"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00312'
SCENE='E00312'
ROW={'origin': 'E00312', 'entrance_id': '100312', 'model': 'Cite3', 'sx': '0.800000005', 'sy': '0.921411037', 'sz': '1.048275828', 'shell_width': '13.312000083', 'shell_depth': '10.734344476', 'ground_storey_height': '3.308787035', 'upper_storey_height': '2.865588326', 'storeys': '3', 'door_width': '1.808000011', 'door_height': '2.526509065', 'door_local_x': '0.000000000', 'threshold_x': '2093.322906494', 'threshold_z': '1337.691889038', 'outward_x': '-0.498790328', 'outward_z': '0.866722683'}
PROFILE=['Cercle des jardiniers lecteurs', 'Cercle des jardiniers lecteurs', 'amateurs classent feuilles et volumes', 'jardiniers_lecteurs', 'herbier', 'effets', 'volumes', '594739', '9b826b', '65766c', 'e9dfcf', '44372c', 'counter:herbariumopen:ledgeropen']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
