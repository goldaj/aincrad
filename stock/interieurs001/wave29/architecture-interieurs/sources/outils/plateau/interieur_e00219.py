"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00219'
SCENE='E00219'
ROW={'origin': 'E00219', 'entrance_id': '100219', 'model': 'Cite1', 'sx': '0.722222210', 'sy': '1.086795092', 'sz': '0.997413774', 'shell_width': '12.017777579', 'shell_depth': '10.213517049', 'ground_storey_height': '4.061353257', 'upper_storey_height': '3.379932735', 'storeys': '3', 'door_width': '1.632222195', 'door_height': '2.979992141', 'door_local_x': '0.000000000', 'threshold_x': '3574.667250748', 'threshold_z': '1304.524838562', 'outward_x': '-0.155227660', 'outward_z': '0.987878724'}
PROFILE=['Maison des comptes de jardin', 'Maison des comptes de jardin', 'occupants partagent volumes et herbier', 'maison_des_comptes_de_jardin', 'volumes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:ledgeropen:planter']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
