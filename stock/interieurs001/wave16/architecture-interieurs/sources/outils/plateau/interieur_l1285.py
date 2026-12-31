"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1285'
SCENE='L1285'
ROW={'origin': 'L1285', 'entrance_id': '301285', 'model': 'Logette1', 'sx': '1.565117478', 'sy': '1.100000024', 'sz': '1.476182580', 'shell_width': '14.599415838', 'shell_depth': '9.305854984', 'ground_storey_height': '4.453900097', 'upper_storey_height': '3.642100079', 'storeys': '2', 'door_width': '2.889206865', 'door_height': '3.164700069', 'door_local_x': '-4.706308257', 'threshold_x': '2570.207178392', 'threshold_z': '3898.083732326', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des maquettes d’école', 'Foyer des maquettes d’école', 'précepteur garde maquettes et ardoises', 'school_models', 'maquette', 'effets', 'graphique', '6a5546', 'ac9674', '87697e', 'ded9ca', '554437', 'framed:bridge:slate']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
