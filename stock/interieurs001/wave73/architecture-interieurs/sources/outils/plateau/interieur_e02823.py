"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02823'
SCENE='E02823'
ROW={'origin': 'E02823', 'entrance_id': '102823', 'model': 'Cite1', 'sx': '0.703333330', 'sy': '1.107582688', 'sz': '1.157758587', 'shell_width': '11.703466607', 'shell_depth': '11.855447929', 'ground_storey_height': '4.139036506', 'upper_storey_height': '3.444582161', 'storeys': '3', 'door_width': '1.589533325', 'door_height': '3.036991731', 'door_local_x': '0.000000000', 'threshold_x': '2737.131892090', 'threshold_z': '1901.527396545', 'outward_x': '-0.623879617', 'outward_z': '-0.781520457'}
PROFILE=["Cabinet des pots d'essai de pigments naturels", "Cabinet des pots d'essai de pigments naturels", 'occupants partagent herbier et graphique', "cabinet_des_pots_d'essai_de_pigments_naturels", 'herbier', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:tilemodel']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
