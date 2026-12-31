"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e02550'
SCENE='E02550'
ROW={'origin': 'E02550', 'entrance_id': '102550', 'model': 'Cite8', 'sx': '0.781666688', 'sy': '0.973724186', 'sz': '0.903448300', 'shell_width': '13.006933695', 'shell_depth': '9.251310588', 'ground_storey_height': '3.728389910', 'upper_storey_height': '3.028282220', 'storeys': '2', 'door_width': '1.766566716', 'door_height': '2.669951719', 'door_local_x': '0.000000000', 'threshold_x': '1797.300178070', 'threshold_z': '1852.118632507', 'outward_x': '-0.436644781', 'outward_z': '-0.899634001'}
PROFILE=['Maison des guides et cartes de quartier', 'Guides du quartier', "guilde d'orientation urbaine non canonique", 'guides_relief', 'carte', 'coffres', 'plans', '68513e', 'b6a075', '55776e', 'e2d9bf', '8e6871', 'axes']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
