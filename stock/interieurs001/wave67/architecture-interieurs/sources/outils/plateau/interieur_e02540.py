"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02540'
SCENE='E02540'
ROW={'origin': 'E02540', 'entrance_id': '102540', 'model': 'Cite9', 'sx': '1.083888870', 'sy': '0.998459995', 'sz': '1.168965490', 'shell_width': '18.035910793', 'shell_depth': '11.970206617', 'ground_storey_height': '3.731245001', 'upper_storey_height': '3.105210584', 'storeys': '3', 'door_width': '2.449588846', 'door_height': '2.737777306', 'door_local_x': '0.000000000', 'threshold_x': '2743.377728577', 'threshold_z': '1858.516356812', 'outward_x': '0.626195649', 'outward_z': '0.779665960'}
PROFILE=['Atelier des socles de clochettes de porte', 'Atelier des socles de clochettes de porte', 'occupants partagent formes et graphique', 'atelier_des_socles_de_clochettes_de_porte', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:bell:modelarch']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
