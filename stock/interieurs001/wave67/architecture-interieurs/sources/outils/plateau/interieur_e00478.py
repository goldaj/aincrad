"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00478'
SCENE='E00478'
ROW={'origin': 'E00478', 'entrance_id': '100478', 'model': 'Cite7', 'sx': '1.417777784', 'sy': '1.112450838', 'sz': '0.884482750', 'shell_width': '23.591822321', 'shell_depth': '9.057103356', 'ground_storey_height': '3.994810960', 'upper_storey_height': '3.459722106', 'storeys': '3', 'door_width': '3.204177791', 'door_height': '3.050340198', 'door_local_x': '0.000000000', 'threshold_x': '3832.270896301', 'threshold_z': '1389.571959534', 'outward_x': '-0.620326752', 'outward_z': '0.784343496'}
PROFILE=['Maison des évaluateurs de boîtes à tissus', 'Maison des évaluateurs de boîtes à tissus', 'occupants partagent formes et lettres', 'maison_des_évaluateurs_de_boîtes_à_tissus', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:memorybox:scale']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
