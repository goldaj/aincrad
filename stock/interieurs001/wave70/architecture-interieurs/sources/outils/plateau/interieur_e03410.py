"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03410'
SCENE='E03410'
ROW={'origin': 'E03410', 'entrance_id': '103410', 'model': 'Cite3', 'sx': '1.241666676', 'sy': '1.028458118', 'sz': '0.862931018', 'shell_width': '20.661333490', 'shell_depth': '8.836413623', 'ground_storey_height': '3.693193103', 'upper_storey_height': '3.198504748', 'storeys': '3', 'door_width': '2.806166688', 'door_height': '2.820032161', 'door_local_x': '0.000000000', 'threshold_x': '3392.136701584', 'threshold_z': '2027.746296387', 'outward_x': '0.202958206', 'outward_z': '0.979187401'}
PROFILE=['Cabinet des pesons de petits reliefs', 'Cabinet des pesons de petits reliefs', 'occupants partagent formes et graphique', 'cabinet_des_pesons_de_petits_reliefs', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:scale:tilemodel']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
