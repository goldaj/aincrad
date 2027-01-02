"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04160'
SCENE='E04160'
ROW={'origin': 'E04160', 'entrance_id': '104160', 'model': 'Cite11', 'sx': '1.222777810', 'sy': '1.116419554', 'sz': '1.061206951', 'shell_width': '20.347022765', 'shell_depth': '10.866759181', 'ground_storey_height': '4.009062618', 'upper_storey_height': '3.472064812', 'storeys': '3', 'door_width': '2.763477852', 'door_height': '3.061222416', 'door_local_x': '0.000000000', 'threshold_x': '4005.780426941', 'threshold_z': '2171.813713989', 'outward_x': '0.279828997', 'outward_z': '-0.960049859'}
PROFILE=['Atelier des toupies en bois de navigation intérieure', 'Atelier des toupies en bois de navigation intérieure', 'occupants partagent formes et carte', 'atelier_des_toupies_en_bois_de_navigation_intérieure', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:top:routeboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
