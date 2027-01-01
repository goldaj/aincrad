"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00146'
SCENE='E00146'
ROW={'origin': 'E00146', 'entrance_id': '100146', 'model': 'Cite11', 'sx': '1.293333307', 'sy': '1.085162640', 'sz': '1.065517230', 'shell_width': '21.521066230', 'shell_depth': '10.910896436', 'ground_storey_height': '3.896819039', 'upper_storey_height': '3.374855809', 'storeys': '3', 'door_width': '2.922933274', 'door_height': '2.975515958', 'door_local_x': '0.000000000', 'threshold_x': '2880.014178162', 'threshold_z': '1274.426753540', 'outward_x': '-0.292538612', 'outward_z': '0.956253711'}
PROFILE=['Maison des petits cercles de musiciens', 'Maison des petits cercles de musiciens', 'occupants partagent formes et lettres', 'maison_des_petits_cercles_de_musiciens', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bell:candlestand']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
