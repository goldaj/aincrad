"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l1301'
SCENE='L1301'
ROW={'origin': 'L1301', 'entrance_id': '301301', 'model': 'Logette0', 'sx': '1.566151619', 'sy': '1.031900048', 'sz': '1.444651246', 'shell_width': '14.609062302', 'shell_depth': '9.107081455', 'ground_storey_height': '4.178163295', 'upper_storey_height': '3.416621060', 'storeys': '3', 'door_width': '2.891115889', 'door_height': '2.968776439', 'door_local_x': '0.000000000', 'threshold_x': '3006.230150679', 'threshold_z': '3659.270021019', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des galons finement liés', 'Logette des galons finement liés', 'artisan d’ornements pour étoffes', 'fine_braid', 'cordes', 'réserve', 'textile', '3c5d47', '5ea68a', '956276', 'ade0cd', '755e54', 'vie']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
