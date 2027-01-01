"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04978'
SCENE='E04978'
ROW={'origin': 'E04978', 'entrance_id': '104978', 'model': 'Cite3', 'sx': '1.210555581', 'sy': '0.988480628', 'sz': '1.016379324', 'shell_width': '20.143644870', 'shell_depth': '10.407724279', 'ground_storey_height': '3.549633933', 'upper_storey_height': '3.074174752', 'storeys': '3', 'door_width': '2.735855613', 'door_height': '2.710413881', 'door_local_x': '0.000000000', 'threshold_x': '2064.848032532', 'threshold_z': '2316.809807129', 'outward_x': '-0.377032660', 'outward_z': '0.926199964'}
PROFILE=['Maison des finisseurs de tissus', 'Maison des finisseurs de tissus', 'occupants partagent formes et lettres', 'maison_des_finisseurs_de_tissus', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:shuttle:comb']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
