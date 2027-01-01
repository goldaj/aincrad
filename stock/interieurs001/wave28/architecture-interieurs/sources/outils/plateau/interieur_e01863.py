"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01863'
SCENE='E01863'
ROW={'origin': 'E01863', 'entrance_id': '101863', 'model': 'Cite4', 'sx': '0.931666661', 'sy': '1.088432670', 'sz': '1.065517269', 'shell_width': '15.502933236', 'shell_depth': '10.910896830', 'ground_storey_height': '4.167608692', 'upper_storey_height': '3.385025603', 'storeys': '2', 'door_width': '2.105566653', 'door_height': '2.984482380', 'door_local_x': '0.000000000', 'threshold_x': '3167.896726074', 'threshold_z': '1718.999011841', 'outward_x': '0.446666335', 'outward_z': '-0.894700612'}
PROFILE=['Maison des petits cadreurs de tissus', 'Maison des petits cadreurs de tissus', 'occupants partagent textile et formes', 'maison_des_petits_cadreurs_de_tissus', 'textile', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:braidframe:shuttle']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
