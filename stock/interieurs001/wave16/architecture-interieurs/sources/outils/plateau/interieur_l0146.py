"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0146'
SCENE='L0146'
ROW={'origin': 'L0146', 'entrance_id': '300146', 'model': 'Logette3', 'sx': '1.361498518', 'sy': '1.017799973', 'sz': '1.254514611', 'shell_width': '12.700058178', 'shell_depth': '7.908460109', 'ground_storey_height': '4.121072093', 'upper_storey_height': '3.369935712', 'storeys': '3', 'door_width': '2.513326265', 'door_height': '2.928210524', 'door_local_x': '0.000000000', 'threshold_x': '3395.570023954', 'threshold_z': '4664.558881050', 'outward_x': '0.183608390', 'outward_z': '0.982999471'}
PROFILE=['Logette des toupies peintes', 'Logette des toupies peintes', 'artisan de petits jouets décoratifs', 'painted_tops', 'pions', 'effets', 'formes', '63503c', 'a48764', '6c8390', 'e8e0d2', '504033', 'pairedplinth:top:pigmenttray']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
