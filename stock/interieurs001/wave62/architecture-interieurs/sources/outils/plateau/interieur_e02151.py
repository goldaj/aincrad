"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02151'
SCENE='E02151'
ROW={'origin': 'E02151', 'entrance_id': '102151', 'model': 'Cite0', 'sx': '1.385000042', 'sy': '0.965183437', 'sz': '0.925862064', 'shell_width': '23.046400702', 'shell_depth': '9.480827540', 'ground_storey_height': '3.695687380', 'upper_storey_height': '3.001720489', 'storeys': '2', 'door_width': '3.130100095', 'door_height': '2.646532984', 'door_local_x': '0.000000000', 'threshold_x': '3284.557296066', 'threshold_z': '1777.601218262', 'outward_x': '-0.215757962', 'outward_z': '-0.976446876'}
PROFILE=['Maison des conservateurs de fioles de salle de fête', 'Maison des conservateurs de fioles de salle de fête', 'occupants partagent formes et lettres', 'maison_des_conservateurs_de_fioles_de_salle_de_fête', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bottle:bell']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
