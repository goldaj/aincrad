"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01416'
SCENE='E01416'
ROW={'origin': 'E01416', 'entrance_id': '101416', 'model': 'Cite0', 'sx': '1.028888843', 'sy': '1.004715562', 'sz': '1.235344795', 'shell_width': '17.120710350', 'shell_depth': '12.649930696', 'ground_storey_height': '3.847055886', 'upper_storey_height': '3.124665397', 'storeys': '2', 'door_width': '2.325288785', 'door_height': '2.754930071', 'door_local_x': '0.000000000', 'threshold_x': '2452.237136345', 'threshold_z': '1630.125109253', 'outward_x': '-0.079503025', 'outward_z': '-0.996834625'}
PROFILE=['Salle des maquettes de ponts pour serres', 'Salle des maquettes de ponts pour serres', 'occupants partagent formes et herbier', 'salle_des_maquettes_de_ponts_pour_serres', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:bridge:planter']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
