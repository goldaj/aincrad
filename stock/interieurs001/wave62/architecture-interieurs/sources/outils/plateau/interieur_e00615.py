"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00615'
SCENE='E00615'
ROW={'origin': 'E00615', 'entrance_id': '100615', 'model': 'Cite8', 'sx': '1.243888905', 'sy': '1.057720900', 'sz': '1.250862103', 'shell_width': '20.698311378', 'shell_depth': '12.808827935', 'ground_storey_height': '4.050013324', 'upper_storey_height': '3.289511998', 'storeys': '2', 'door_width': '2.811188925', 'door_height': '2.900270707', 'door_local_x': '0.000000000', 'threshold_x': '3244.851426620', 'threshold_z': '1421.063648682', 'outward_x': '0.075152764', 'outward_z': '-0.997172032'}
PROFILE=['Foyer des fabricants de housses de lampes', 'Foyer des fabricants de housses de lampes', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_lampes', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:sewingbox:measure']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
