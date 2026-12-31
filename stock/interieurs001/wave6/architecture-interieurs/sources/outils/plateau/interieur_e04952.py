"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e04952'
SCENE='E04952'
ROW={'origin': 'E04952', 'entrance_id': '104952', 'model': 'Cite4', 'sx': '1.316111104', 'sy': '0.971453905', 'sz': '1.198275868', 'shell_width': '21.900088767', 'shell_depth': '12.270344885', 'ground_storey_height': '3.719697003', 'upper_storey_height': '3.021221645', 'storeys': '2', 'door_width': '2.974411095', 'door_height': '2.663726608', 'door_local_x': '0.000000000', 'threshold_x': '1760.760964050', 'threshold_z': '2312.672899780', 'outward_x': '0.689619560', 'outward_z': '0.724171846'}
PROFILE=['Cercle des amis des jeux de forme', 'Jeux de forme', 'amis qui étudient et jouent avec formes décoratives', 'formes_amis', 'formes', 'assises', 'pions', '735349', 'ba8a6a', '679971', 'dec8af', '665775', 'salon']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
