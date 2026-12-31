"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e03168'
SCENE='E03168'
ROW={'origin': 'E03168', 'entrance_id': '103168', 'model': 'Cite1', 'sx': '0.938888868', 'sy': '0.986561954', 'sz': '1.029310347', 'shell_width': '15.623110770', 'shell_depth': '10.540137957', 'ground_storey_height': '3.686782022', 'upper_storey_height': '3.068207677', 'storeys': '3', 'door_width': '2.121888843', 'door_height': '2.705152878', 'door_local_x': '0.000000000', 'threshold_x': '2359.878761597', 'threshold_z': '1980.008722229', 'outward_x': '-0.504979629', 'outward_z': '0.863131261'}
PROFILE=['Foyer de la collection des cordons', 'Collection de cordons', 'famille qui conserve textiles et rubans', 'cordons_collection', 'textile', 'coffres', 'rouleaux', '44536a', '6677b2', '774f60', 'afb4de', '5b7557', 'galerie']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
