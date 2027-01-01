"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02402'
SCENE='E02402'
ROW={'origin': 'E02402', 'entrance_id': '102402', 'model': 'Cite1', 'sx': '0.826666663', 'sy': '1.051386714', 'sz': '0.900862075', 'shell_width': '13.755733268', 'shell_depth': '9.224827649', 'ground_storey_height': '3.929032150', 'upper_storey_height': '3.269812680', 'storeys': '3', 'door_width': '1.868266658', 'door_height': '2.882902370', 'door_local_x': '0.000000000', 'threshold_x': '1092.261251526', 'threshold_z': '1832.714391785', 'outward_x': '0.492423547', 'outward_z': '0.870355703'}
PROFILE=['Salle des maquettes de ponts de jardin de lecture', 'Salle des maquettes de ponts de jardin de lecture', 'occupants partagent carte et lettres', 'salle_des_maquettes_de_ponts_de_jardin_de_lecture', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:bridge:bookrest']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
