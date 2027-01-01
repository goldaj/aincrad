"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e01075'
SCENE='E01075'
ROW={'origin': 'E01075', 'entrance_id': '101075', 'model': 'Cite9', 'sx': '1.165555557', 'sy': '0.989561915', 'sz': '1.093103436', 'shell_width': '19.394844473', 'shell_depth': '11.193379188', 'ground_storey_height': '3.697992878', 'upper_storey_height': '3.077537557', 'storeys': '3', 'door_width': '2.634155559', 'door_height': '2.713378772', 'door_local_x': '0.000000000', 'threshold_x': '1477.289651489', 'threshold_z': '1556.227768250', 'outward_x': '0.587785266', 'outward_z': '0.809016985'}
PROFILE=['École de mesure des matières', 'École de mesure des matières', 'apprentis apprennent pesée et règles', 'matiere_mesuree', 'formes', 'effets', 'jetons', '63503c', 'a48764', '8b6656', 'ded9ca', '504033', 'counter:scale:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
