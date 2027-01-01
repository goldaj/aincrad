"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00448'
SCENE='E00448'
ROW={'origin': 'E00448', 'entrance_id': '100448', 'model': 'Cite2', 'sx': '1.053888887', 'sy': '0.984906077', 'sz': '1.072413783', 'shell_width': '17.536711086', 'shell_depth': '10.981517142', 'ground_storey_height': '3.970156398', 'upper_storey_height': '3.063057901', 'storeys': '2', 'door_width': '2.381788885', 'door_height': '2.700612464', 'door_local_x': '0.000000000', 'threshold_x': '1862.806024170', 'threshold_z': '1382.138520203', 'outward_x': '0.591168878', 'outward_z': '0.806547802'}
PROFILE=['Maison des lectures à la lanterne', 'Maison des lectures à la lanterne', 'occupants partagent volumes et lettres', 'lectures_à_la_lanterne', 'volumes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:bookrest:candlestand']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
