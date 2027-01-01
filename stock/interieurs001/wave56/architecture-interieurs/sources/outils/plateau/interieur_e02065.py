"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02065'
SCENE='E02065'
ROW={'origin': 'E02065', 'entrance_id': '102065', 'model': 'Cite1', 'sx': '1.051666692', 'sy': '0.955365956', 'sz': '1.222413751', 'shell_width': '17.499733763', 'shell_depth': '12.517516806', 'ground_storey_height': '3.570202577', 'upper_storey_height': '2.971188123', 'storeys': '3', 'door_width': '2.376766725', 'door_height': '2.619613451', 'door_local_x': '0.000000000', 'threshold_x': '2095.463110962', 'threshold_z': '1762.807081909', 'outward_x': '0.518176301', 'outward_z': '-0.855273828'}
PROFILE=['Foyer des semis de plantes à bulbes', 'Foyer des semis de plantes à bulbes', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_bulbes', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:planter:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
