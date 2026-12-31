"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e03439'
SCENE='E03439'
ROW={'origin': 'E03439', 'entrance_id': '103439', 'model': 'Cite9', 'sx': '1.200555534', 'sy': '1.123065233', 'sz': '0.878448306', 'shell_width': '19.977244091', 'shell_depth': '8.995310654', 'ground_storey_height': '4.196894777', 'upper_storey_height': '3.492732875', 'storeys': '3', 'door_width': '2.713255508', 'door_height': '3.079444870', 'door_local_x': '0.000000000', 'threshold_x': '2433.642087402', 'threshold_z': '2025.798972473', 'outward_x': '-0.602093751', 'outward_z': '-0.798425397'}
PROFILE=['Salon des contes de voyage à trois', 'Contes de voyage', 'groupe de trois conteurs amateurs', 'trois_conteurs', 'manuscrit', 'banquettes', 'masques', '654547', 'b88f6d', '825d80', 'e6d3bc', '637c67', 'theatre']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
