"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e02123'
SCENE='E02123'
ROW={'origin': 'E02123', 'entrance_id': '102123', 'model': 'Rue4', 'sx': '0.747222239', 'sy': '1.033054590', 'sz': '1.108620686', 'shell_width': '12.433778059', 'shell_depth': '11.352275820', 'ground_storey_height': '4.085730904', 'upper_storey_height': '3.212799776', 'storeys': '2', 'door_width': '1.388338920', 'door_height': '2.757222701', 'door_local_x': '0.000000000', 'threshold_x': '1999.612519226', 'threshold_z': '1772.974055786', 'outward_x': '0.514888437', 'outward_z': '-0.857257194'}
PROFILE=['Librairie des lectures au soir', 'Lectures au soir', 'libraire et cercle de lecteurs', 'bibliotheque', 'volumes', 'sieges', 'lampes', '493e43', 'b09b75', '4d536e', 'e2d5b9', '785746', 'cabinet']
INDEX=4
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
