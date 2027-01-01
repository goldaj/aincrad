"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02861'
SCENE='E02861'
ROW={'origin': 'E02861', 'entrance_id': '102861', 'model': 'Cite10', 'sx': '1.261666642', 'sy': '1.041213155', 'sz': '1.125000001', 'shell_width': '20.994132919', 'shell_depth': '11.520000013', 'ground_storey_height': '4.197130227', 'upper_storey_height': '3.238172911', 'storeys': '2', 'door_width': '2.851366610', 'door_height': '2.855006470', 'door_local_x': '0.000000000', 'threshold_x': '2287.681585083', 'threshold_z': '1918.269831543', 'outward_x': '-0.565686845', 'outward_z': '0.824620151'}
PROFILE=['Maison des conservateurs de fioles de teintures', 'Maison des conservateurs de fioles de teintures', 'occupants partagent formes et graphique', 'maison_des_conservateurs_de_fioles_de_teintures', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:bottle:pigmenttray']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
