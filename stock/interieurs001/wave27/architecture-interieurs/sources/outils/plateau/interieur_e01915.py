"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01915'
SCENE='E01915'
ROW={'origin': 'E01915', 'entrance_id': '101915', 'model': 'Cite6', 'sx': '0.779999994', 'sy': '0.995848179', 'sz': '1.214655174', 'shell_width': '12.979199907', 'shell_depth': '12.438068986', 'ground_storey_height': '4.014264009', 'upper_storey_height': '3.097087836', 'storeys': '2', 'door_width': '1.762799987', 'door_height': '2.730615706', 'door_local_x': '0.000000000', 'threshold_x': '3459.169635925', 'threshold_z': '1731.474850464', 'outward_x': '-0.234802814', 'outward_z': '-0.972043023'}
PROFILE=['Salle des correspondances et bouteilles', 'Salle des correspondances et bouteilles', 'occupants partagent lettres et tasses', 'correspondances_et_bouteilles', 'lettres', 'effets', 'tasses', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:writingcase:bottle']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
