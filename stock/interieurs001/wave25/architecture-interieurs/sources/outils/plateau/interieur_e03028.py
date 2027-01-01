"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03028'
SCENE='E03028'
ROW={'origin': 'E03028', 'entrance_id': '103028', 'model': 'Cite6', 'sx': '1.427222236', 'sy': '1.034051061', 'sz': '1.229310349', 'shell_width': '23.748978004', 'shell_depth': '12.588137974', 'ground_storey_height': '4.168259826', 'upper_storey_height': '3.215898799', 'storeys': '2', 'door_width': '3.225522253', 'door_height': '2.835368008', 'door_local_x': '0.000000000', 'threshold_x': '2378.941798096', 'threshold_z': '1950.379133911', 'outward_x': '-0.511293097', 'outward_z': '0.859406405'}
PROFILE=['Salle des formes et proportions', 'Salle des formes et proportions', 'occupants partagent maquette et graphique', 'formes_et_proportions', 'maquette', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:modelarch:measure']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
