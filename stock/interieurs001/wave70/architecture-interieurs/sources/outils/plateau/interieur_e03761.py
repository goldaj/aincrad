"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03761'
SCENE='E03761'
ROW={'origin': 'E03761', 'entrance_id': '103761', 'model': 'Cite7', 'sx': '1.018888930', 'sy': '1.131468892', 'sz': '1.221551682', 'shell_width': '16.954311798', 'shell_depth': '12.508689229', 'ground_storey_height': '4.063104792', 'upper_storey_height': '3.518868254', 'storeys': '3', 'door_width': '2.302688982', 'door_height': '3.102487702', 'door_local_x': '0.000000000', 'threshold_x': '1048.265879784', 'threshold_z': '2109.220984497', 'outward_x': '-0.032631861', 'outward_z': '0.999467439'}
PROFILE=['Atelier de passerelles à guirlandes tissées', 'Atelier de passerelles à guirlandes tissées', 'occupants partagent formes et effets', 'atelier_de_passerelles_à_guirlandes_tissées', 'formes', 'effets', 'effets', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:bridge:weavepanel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
