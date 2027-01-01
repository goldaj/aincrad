"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04485'
SCENE='E04485'
ROW={'origin': 'E04485', 'entrance_id': '104485', 'model': 'Cite0', 'sx': '0.867222221', 'sy': '1.008729219', 'sz': '0.974137904', 'shell_width': '14.430577765', 'shell_depth': '9.975172139', 'ground_storey_height': '3.862424181', 'upper_storey_height': '3.137147872', 'storeys': '2', 'door_width': '1.959922220', 'door_height': '2.765935520', 'door_local_x': '0.000000000', 'threshold_x': '4311.769829407', 'threshold_z': '2228.056763306', 'outward_x': '0.332819560', 'outward_z': '-0.942990530'}
PROFILE=['Atelier des chandeliers de tables de halte', 'Atelier des chandeliers de tables de halte', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_tables_de_halte', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:candlestand:quillstand']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
