"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e02297'
SCENE='E02297'
ROW={'origin': 'E02297', 'entrance_id': '102297', 'model': 'Cite11', 'sx': '1.166666704', 'sy': '0.978057623', 'sz': '1.150862038', 'shell_width': '19.413333960', 'shell_depth': '11.784827272', 'ground_storey_height': '3.512204924', 'upper_storey_height': '3.041759207', 'storeys': '3', 'door_width': '2.636666752', 'door_height': '2.681834002', 'door_local_x': '0.000000000', 'threshold_x': '4186.483333435', 'threshold_z': '1814.858912964', 'outward_x': '-0.316808060', 'outward_z': '0.948489669'}
PROFILE=['Foyer des petites maquettes de toits', 'Maquettes de toits', 'famille de bâtisseurs curieux des couvertures', 'toits_display', 'maquette', 'réserve', 'pierres', '446a52', '6ec29d', '55486b', 'afdecf', '756a57', 'galerie']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
