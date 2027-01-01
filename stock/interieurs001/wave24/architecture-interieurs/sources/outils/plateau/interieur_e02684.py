"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02684'
SCENE='E02684'
ROW={'origin': 'E02684', 'entrance_id': '102684', 'model': 'Cite0', 'sx': '0.929444466', 'sy': '1.089042425', 'sz': '0.917241375', 'shell_width': '15.465955914', 'shell_depth': '9.392551685', 'ground_storey_height': '4.169943446', 'upper_storey_height': '3.386921942', 'storeys': '2', 'door_width': '2.100544493', 'door_height': '2.986154330', 'door_local_x': '0.000000000', 'threshold_x': '2671.337210388', 'threshold_z': '1884.729023438', 'outward_x': '0.584957676', 'outward_z': '0.811063818'}
PROFILE=['Maison des feuilles et tasses', 'Maison des feuilles et tasses', 'voisins gardent herbier et vaisselle de collation', 'feuilles_tasses', 'herbier', 'effets', 'tasses', '594739', '9b826b', '8a815f', 'e9dfcf', '44372c', 'counter:herbariumopen:bottle']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
