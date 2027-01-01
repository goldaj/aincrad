"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03896'
SCENE='E03896'
ROW={'origin': 'E03896', 'entrance_id': '103896', 'model': 'Cite5', 'sx': '1.423333342', 'sy': '1.022304773', 'sz': '0.958620685', 'shell_width': '23.684266804', 'shell_depth': '9.816275816', 'ground_storey_height': '3.820352938', 'upper_storey_height': '3.179367845', 'storeys': '3', 'door_width': '3.216733352', 'door_height': '2.803159688', 'door_local_x': '0.000000000', 'threshold_x': '4298.299572449', 'threshold_z': '2124.837363586', 'outward_x': '0.336109159', 'outward_z': '-0.941823037'}
PROFILE=['Salle des correspondants du soir', 'Salle des correspondants du soir', 'habitants tiennent correspondance de quartier', 'correspondants_soir', 'lettres', 'effets', 'volumes', '735741', 'b18b5f', '627e78', 'e9dfcf', '59422f', 'steppedbench:writingcase:ledgeropen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
