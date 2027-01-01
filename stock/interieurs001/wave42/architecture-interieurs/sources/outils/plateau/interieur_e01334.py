"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01334'
SCENE='E01334'
ROW={'origin': 'E01334', 'entrance_id': '101334', 'model': 'Cite1', 'sx': '1.281111133', 'sy': '1.003509998', 'sz': '1.087931006', 'shell_width': '21.317689250', 'shell_depth': '11.140413500', 'ground_storey_height': '3.750116864', 'upper_storey_height': '3.120916095', 'storeys': '3', 'door_width': '2.895311160', 'door_height': '2.751624415', 'door_local_x': '0.000000000', 'threshold_x': '2306.924772453', 'threshold_z': '1621.449956665', 'outward_x': '0.085243026', 'outward_z': '0.996360189'}
PROFILE=['Salon des herbiers de printemps', 'Salon des herbiers de printemps', 'occupants partagent herbier et lettres', 'salon_des_herbiers_de_printemps', 'herbier', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:herbariumopen:bookrest']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
