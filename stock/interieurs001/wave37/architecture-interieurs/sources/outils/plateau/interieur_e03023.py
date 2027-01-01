"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03023'
SCENE='E03023'
ROW={'origin': 'E03023', 'entrance_id': '103023', 'model': 'Cite8', 'sx': '1.084444424', 'sy': '1.082148910', 'sz': '1.203448265', 'shell_width': '18.045155212', 'shell_depth': '12.323310236', 'ground_storey_height': '4.143548175', 'upper_storey_height': '3.365483109', 'storeys': '2', 'door_width': '2.450844398', 'door_height': '2.967252310', 'door_local_x': '0.000000000', 'threshold_x': '1039.533382506', 'threshold_z': '1950.381517334', 'outward_x': '-0.005934085', 'outward_z': '0.999982393'}
PROFILE=['Maison des sonneurs au repos', 'Maison des sonneurs au repos', 'occupants partagent formes et lettres', 'maison_des_sonneurs_au_repos', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:bell:writingcase']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
