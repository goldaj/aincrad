"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04112'
SCENE='E04112'
ROW={'origin': 'E04112', 'entrance_id': '104112', 'model': 'Cite4', 'sx': '1.026111124', 'sy': '1.031260371', 'sz': '1.093965527', 'shell_width': '17.074489100', 'shell_depth': '11.202206993', 'ground_storey_height': '3.948695961', 'upper_storey_height': '3.207219754', 'storeys': '2', 'door_width': '2.319011140', 'door_height': '2.827715938', 'door_local_x': '0.000000000', 'threshold_x': '2381.394896545', 'threshold_z': '2173.629426575', 'outward_x': '-0.609730260', 'outward_z': '0.792608990'}
PROFILE=['Maison des petits chemins illustrés', 'Maison des petits chemins illustrés', 'amis dessinent itinéraires de loisirs', 'petits_chemins_illustres', 'carte', 'effets', 'graphique', '6a5546', 'ac9674', '6f728a', 'e3dac6', '554437', 'framed:routeboard:slate']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
