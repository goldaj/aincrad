"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02946'
SCENE='E02946'
ROW={'origin': 'E02946', 'entrance_id': '102946', 'model': 'Cite9', 'sx': '1.323333303', 'sy': '1.062891722', 'sz': '1.140517215', 'shell_width': '22.020266160', 'shell_depth': '11.678896277', 'ground_storey_height': '3.972026364', 'upper_storey_height': '3.305593255', 'storeys': '3', 'door_width': '2.990733265', 'door_height': '2.914449101', 'door_local_x': '0.000000000', 'threshold_x': '3618.302497711', 'threshold_z': '1934.942423706', 'outward_x': '-0.403704986', 'outward_z': '0.914889220'}
PROFILE=['Cercle des plans de petites terrasses', 'Cercle des plans de petites terrasses', 'occupants partagent carte et maquette', 'cercle_des_plans_de_petites_terrasses', 'carte', 'effets', 'maquette', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:routeboard:modelarch']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
