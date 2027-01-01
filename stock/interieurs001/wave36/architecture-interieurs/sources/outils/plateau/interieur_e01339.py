"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01339'
SCENE='E01339'
ROW={'origin': 'E01339', 'entrance_id': '101339', 'model': 'Cite4', 'sx': '1.002222213', 'sy': '0.981346071', 'sz': '1.043103436', 'shell_width': '16.676977627', 'shell_depth': '10.681379185', 'ground_storey_height': '3.757574105', 'upper_storey_height': '3.051986280', 'storeys': '2', 'door_width': '2.265022202', 'door_height': '2.690850926', 'door_local_x': '0.000000000', 'threshold_x': '3025.134924622', 'threshold_z': '1612.583789978', 'outward_x': '0.530807028', 'outward_z': '-0.847492713'}
PROFILE=['Atelier des métiers de galons', 'Atelier des métiers de galons', 'occupants partagent textile et formes', 'atelier_des_métiers_de_galons', 'textile', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:braidframe:comb']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
