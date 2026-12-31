"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e01921'
SCENE='E01921'
ROW={'origin': 'E01921', 'entrance_id': '101921', 'model': 'Cite3', 'sx': '1.297777829', 'sy': '1.007871032', 'sz': '0.815517237', 'shell_width': '21.595023067', 'shell_depth': '8.350896511', 'ground_storey_height': '3.619264875', 'upper_storey_height': '3.134478909', 'storeys': '3', 'door_width': '2.932977892', 'door_height': '2.763582369', 'door_local_x': '0.000000000', 'threshold_x': '4301.276859589', 'threshold_z': '1742.836664734', 'outward_x': '-0.304864297', 'outward_z': '0.952395800'}
PROFILE=['Maison du théâtre de rue', 'Théâtre de rue', 'acteurs amateurs de saynètes', 'scene', 'masques', 'banquettes', 'costumes', '523c33', 'c08651', '723f60', 'edcea4', '59624c', 'theatre']
INDEX=7
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
