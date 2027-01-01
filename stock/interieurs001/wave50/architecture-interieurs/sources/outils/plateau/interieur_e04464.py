"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04464'
SCENE='E04464'
ROW={'origin': 'E04464', 'entrance_id': '104464', 'model': 'Cite2', 'sx': '1.349444383', 'sy': '1.040024042', 'sz': '1.025000014', 'shell_width': '22.454754533', 'shell_depth': '10.496000144', 'ground_storey_height': '4.192336914', 'upper_storey_height': '3.234474771', 'storeys': '2', 'door_width': '3.049744306', 'door_height': '2.851745924', 'door_local_x': '0.000000000', 'threshold_x': '3385.252825317', 'threshold_z': '2232.924605408', 'outward_x': '-0.603486367', 'outward_z': '0.797373316'}
PROFILE=['Maison des planteurs et copistes', 'Maison des planteurs et copistes', 'occupants partagent herbier et lettres', 'maison_des_planteurs_et_copistes', 'herbier', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:rake:ledgeropen']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
