"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04405'
SCENE='E04405'
ROW={'origin': 'E04405', 'entrance_id': '104405', 'model': 'Cite10', 'sx': '0.776111132', 'sy': '1.003462076', 'sz': '0.837068950', 'shell_width': '12.914489237', 'shell_depth': '8.571586053', 'ground_storey_height': '4.044955629', 'upper_storey_height': '3.120767057', 'storeys': '2', 'door_width': '1.754011158', 'door_height': '2.751493013', 'door_local_x': '0.000000000', 'threshold_x': '1983.090676880', 'threshold_z': '2223.810752563', 'outward_x': '0.352495054', 'outward_z': '0.935813676'}
PROFILE=['Cercle des études de chemins et bois', 'Cercle des études de chemins et bois', 'occupants partagent carte et formes', 'études_de_chemins_et_bois', 'carte', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:routeboard:bridge']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
