"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03667'
SCENE='E03667'
ROW={'origin': 'E03667', 'entrance_id': '103667', 'model': 'Cite6', 'sx': '1.062222218', 'sy': '1.003287911', 'sz': '1.139655181', 'shell_width': '17.675377704', 'shell_depth': '11.670069052', 'ground_storey_height': '4.044253571', 'upper_storey_height': '3.120225405', 'storeys': '2', 'door_width': '2.400622212', 'door_height': '2.751015453', 'door_local_x': '0.000000000', 'threshold_x': '1018.106407449', 'threshold_z': '2089.114967041', 'outward_x': '-0.005759555', 'outward_z': '0.999983414'}
PROFILE=['Cercle des lecteurs de lettres', 'Cercle des lecteurs de lettres', 'occupants partagent volumes et lettres', 'cercle_des_lecteurs_de_lettres', 'volumes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:bookrest:quillstand']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
