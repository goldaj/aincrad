"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e03448'
SCENE='E03448'
ROW={'origin': 'E03448', 'entrance_id': '103448', 'model': 'Rue3', 'sx': '1.073333363', 'sy': '0.932895660', 'sz': '0.862931051', 'shell_width': '17.860267154', 'shell_depth': '8.836413957', 'ground_storey_height': '3.596312771', 'upper_storey_height': '2.901305504', 'storeys': '3', 'door_width': '1.994253388', 'door_height': '2.489898518', 'door_local_x': '0.000000000', 'threshold_x': '4214.896072083', 'threshold_z': '2035.452113342', 'outward_x': '-0.353964589', 'outward_z': '0.935258825'}
PROFILE=['Poterie des plats festifs', 'Plats festifs', 'potier de plats de table et bols décorés', 'plats_eventail', 'tasses', 'étagères', 'pots', '765846', 'bca07c', '708088', 'e6d5bd', 'a36f58', 'galerie']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
