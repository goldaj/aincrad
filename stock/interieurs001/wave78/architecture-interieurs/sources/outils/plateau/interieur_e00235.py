"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00235'
SCENE='E00235'
ROW={'origin': 'E00235', 'entrance_id': '100235', 'model': 'Cite3', 'sx': '1.146111100', 'sy': '1.078208208', 'sz': '1.194827576', 'shell_width': '19.071288698', 'shell_depth': '12.235034373', 'ground_storey_height': '3.871845675', 'upper_storey_height': '3.353227527', 'storeys': '3', 'door_width': '2.590211085', 'door_height': '2.956446907', 'door_local_x': '0.000000000', 'threshold_x': '3126.340295410', 'threshold_z': '1300.099686279', 'outward_x': '-0.534499853', 'outward_z': '-0.845168568'}
PROFILE=['Bureau des étalons de sonnettes de marché', 'Bureau des étalons de sonnettes de marché', 'occupants partagent formes et lettres', 'bureau_des_étalons_de_sonnettes_de_marché', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:bell:measure']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
