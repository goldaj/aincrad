"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04140'
SCENE='E04140'
ROW={'origin': 'E04140', 'entrance_id': '104140', 'model': 'Cite7', 'sx': '0.943333327', 'sy': '1.090001464', 'sz': '1.216379359', 'shell_width': '15.697066557', 'shell_depth': '12.455724635', 'ground_storey_height': '3.914195257', 'upper_storey_height': '3.389904553', 'storeys': '3', 'door_width': '2.131933318', 'door_height': '2.988784014', 'door_local_x': '0.000000000', 'threshold_x': '2546.665103760', 'threshold_z': '2168.425471191', 'outward_x': '0.561216951', 'outward_z': '-0.827668734'}
PROFILE=['Cercle des observateurs de plantes', 'Cercle des observateurs de plantes', 'occupants partagent herbier et graphique', 'cercle_des_observateurs_de_plantes', 'herbier', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:planter:herbariumopen']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
