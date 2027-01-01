"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04779'
SCENE='E04779'
ROW={'origin': 'E04779', 'entrance_id': '104779', 'model': 'Cite11', 'sx': '1.228333351', 'sy': '1.020161510', 'sz': '1.193965521', 'shell_width': '20.439466958', 'shell_depth': '12.226206937', 'ground_storey_height': '3.663399981', 'upper_storey_height': '3.172702295', 'storeys': '3', 'door_width': '2.776033373', 'door_height': '2.797282859', 'door_local_x': '0.000000000', 'threshold_x': '2824.476310730', 'threshold_z': '2274.506658936', 'outward_x': '-0.605849551', 'outward_z': '-0.795579236'}
PROFILE=['Foyer des jardiniers de jardins de danse', 'Foyer des jardiniers de jardins de danse', 'occupants partagent herbier et formes', 'foyer_des_jardiniers_de_jardins_de_danse', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:rake:bell']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
