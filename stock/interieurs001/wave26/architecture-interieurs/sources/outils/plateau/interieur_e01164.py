"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01164'
SCENE='E01164'
ROW={'origin': 'E01164', 'entrance_id': '101164', 'model': 'Cite5', 'sx': '1.182777812', 'sy': '1.050142884', 'sz': '1.196551692', 'shell_width': '19.681422795', 'shell_depth': '12.252689329', 'ground_storey_height': '3.924383958', 'upper_storey_height': '3.265944370', 'storeys': '3', 'door_width': '2.673077856', 'door_height': '2.879491789', 'door_local_x': '0.000000000', 'threshold_x': '1851.707359314', 'threshold_z': '1580.920708008', 'outward_x': '0.446822497', 'outward_z': '0.894622633'}
PROFILE=['Cercle des jeux de placement sans enjeu', 'Cercle des jeux de placement sans enjeu', 'occupants partagent jetons et pions', 'jeux_de_placement_sans_enjeu', 'jetons', 'effets', 'pions', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:gameboard:beadtray']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
