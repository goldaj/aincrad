"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00669'
SCENE='E00669'
ROW={'origin': 'E00669', 'entrance_id': '100669', 'model': 'Cite6', 'sx': '1.266111086', 'sy': '1.024904490', 'sz': '0.865517240', 'shell_width': '21.068088469', 'shell_depth': '8.862896540', 'ground_storey_height': '4.131389997', 'upper_storey_height': '3.187452962', 'storeys': '2', 'door_width': '2.861411054', 'door_height': '2.810288110', 'door_local_x': '0.000000000', 'threshold_x': '2629.985049286', 'threshold_z': '1440.648020935', 'outward_x': '-0.452434696', 'outward_z': '-0.891797536'}
PROFILE=['Maison des peseurs des récoltes séchées', 'Maison des peseurs des récoltes séchées', 'occupants partagent herbier et formes', 'maison_des_peseurs_des_récoltes_séchées', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:scale:herbbox']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
