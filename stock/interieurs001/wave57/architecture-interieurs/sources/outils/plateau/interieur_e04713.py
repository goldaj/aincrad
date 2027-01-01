"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04713'
SCENE='E04713'
ROW={'origin': 'E04713', 'entrance_id': '104713', 'model': 'Cite8', 'sx': '1.126666677', 'sy': '1.020852685', 'sz': '1.108620693', 'shell_width': '18.747733508', 'shell_depth': '11.352275897', 'ground_storey_height': '3.908844931', 'upper_storey_height': '3.174851850', 'storeys': '2', 'door_width': '2.546266690', 'door_height': '2.799178062', 'door_local_x': '0.000000000', 'threshold_x': '685.343877258', 'threshold_z': '2263.635381470', 'outward_x': '0.594401795', 'outward_z': '-0.804168208'}
PROFILE=['Foyer des jardiniers de terrasses fleuries', 'Foyer des jardiniers de terrasses fleuries', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_terrasses_fleuries', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:rake:bookrest']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
