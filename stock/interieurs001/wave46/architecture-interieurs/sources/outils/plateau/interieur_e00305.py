"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00305'
SCENE='E00305'
ROW={'origin': 'E00305', 'entrance_id': '100305', 'model': 'Cite11', 'sx': '1.376111106', 'sy': '0.992869496', 'sz': '0.842241381', 'shell_width': '22.898488798', 'shell_depth': '8.624551743', 'ground_storey_height': '3.565394361', 'upper_storey_height': '3.087824134', 'storeys': '3', 'door_width': '3.110011099', 'door_height': '2.722448159', 'door_local_x': '0.000000000', 'threshold_x': '2167.783634491', 'threshold_z': '1326.448271484', 'outward_x': '0.497125407', 'outward_z': '-0.867678702'}
PROFILE=['Foyer des guides de jardins', 'Foyer des guides de jardins', 'occupants partagent carte et herbier', 'foyer_des_guides_de_jardins', 'carte', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:routeboard:rake']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
