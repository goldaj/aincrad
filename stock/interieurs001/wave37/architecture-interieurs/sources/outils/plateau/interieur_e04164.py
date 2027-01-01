"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04164'
SCENE='E04164'
ROW={'origin': 'E04164', 'entrance_id': '104164', 'model': 'Cite3', 'sx': '0.876111134', 'sy': '1.125526786', 'sz': '1.116379318', 'shell_width': '14.578489270', 'shell_depth': '11.431724213', 'ground_storey_height': '4.041766688', 'upper_storey_height': '3.500388304', 'storeys': '3', 'door_width': '1.980011163', 'door_height': '3.086194447', 'door_local_x': '0.000000000', 'threshold_x': '4803.079370117', 'threshold_z': '2173.574762573', 'outward_x': '-0.544199819', 'outward_z': '-0.838955635'}
PROFILE=['Cercle des passerelles couvertes', 'Cercle des passerelles couvertes', 'occupants partagent maquette et formes', 'cercle_des_passerelles_couvertes', 'maquette', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:bridge:moulding']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
