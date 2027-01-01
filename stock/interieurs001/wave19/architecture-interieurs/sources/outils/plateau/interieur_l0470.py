"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0470'
SCENE='L0470'
ROW={'origin': 'L0470', 'entrance_id': '300470', 'model': 'Logette0', 'sx': '1.066616774', 'sy': '1.017799973', 'sz': '1.195953846', 'shell_width': '9.949401264', 'shell_depth': '7.539293045', 'ground_storey_height': '4.121072093', 'upper_storey_height': '3.369935712', 'storeys': '3', 'door_width': '1.968974564', 'door_height': '2.928210524', 'door_local_x': '0.000000000', 'threshold_x': '3069.498908165', 'threshold_z': '3441.803220119', 'outward_x': '-1.000000000', 'outward_z': '-0.000000673'}
PROFILE=['Logette des affaires du corridor', 'Logette des affaires du corridor', 'habitants classent clés décoratives et attaches', 'affaires_corridor', 'formes', 'effets', 'sacs', '63503c', 'a48764', '927b64', 'ded9ca', '504033', 'shelf:clasp:memorybox']
INDEX=11
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
