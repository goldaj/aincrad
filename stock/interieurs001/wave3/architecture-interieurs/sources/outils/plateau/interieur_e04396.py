"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e04396'
SCENE='E04396'
ROW={'origin': 'E04396', 'entrance_id': '104396', 'model': 'Rue2', 'sx': '1.355555590', 'sy': '1.071544766', 'sz': '0.887931009', 'shell_width': '22.556445012', 'shell_depth': '9.092413528', 'ground_storey_height': '4.095444097', 'upper_storey_height': '3.332504224', 'storeys': '2', 'door_width': '2.518622286', 'door_height': '2.859952982', 'door_local_x': '0.000000000', 'threshold_x': '3939.132118607', 'threshold_z': '2222.859994507', 'outward_x': '-0.267911056', 'outward_z': '0.963443650'}
PROFILE=["Draperie des tissus d'hiver", "Tissus d'hiver", 'drapier de tissus épais et linge de maison', 'hiver_meuble_tissu', 'textile', 'coffres', 'rouleaux', '634d49', 'b29b7a', '716389', 'e3d8c6', '8b6572', 'axes']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
