"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04953'
SCENE='E04953'
ROW={'origin': 'E04953', 'entrance_id': '104953', 'model': 'Cite1', 'sx': '1.383333307', 'sy': '1.021307707', 'sz': '1.243965463', 'shell_width': '23.018666221', 'shell_depth': '12.738206345', 'ground_storey_height': '3.816626900', 'upper_storey_height': '3.176266968', 'storeys': '3', 'door_width': '3.126333273', 'door_height': '2.800425732', 'door_local_x': '0.000000000', 'threshold_x': '3800.344966431', 'threshold_z': '2302.571693115', 'outward_x': '-0.443540519', 'outward_z': '-0.896254321'}
PROFILE=['Salle des courriers de retour', 'Salle des courriers de retour', 'amis rédigent lettres et notes après voyage', 'courriers_retour', 'lettres', 'effets', 'volumes', '594739', '9b826b', '8a815f', 'e9dfcf', '44372c', 'shelf:writingcase:bookrest']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
