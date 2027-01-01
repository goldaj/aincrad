"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02779'
SCENE='E02779'
ROW={'origin': 'E02779', 'entrance_id': '102779', 'model': 'Cite9', 'sx': '1.349999964', 'sy': '1.119137645', 'sz': '0.948275870', 'shell_width': '22.463999408', 'shell_depth': '9.710344908', 'ground_storey_height': '4.182217378', 'upper_storey_height': '3.480518075', 'storeys': '3', 'door_width': '3.050999920', 'door_height': '3.068675422', 'door_local_x': '0.000000000', 'threshold_x': '2591.775296326', 'threshold_z': '1894.397145081', 'outward_x': '-0.639438999', 'outward_z': '-0.768841834'}
PROFILE=['Salle des plans de ruelles', 'Salle des plans de ruelles', 'occupants partagent carte et volumes', 'salle_des_plans_de_ruelles', 'carte', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:routeboard:quillstand']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
