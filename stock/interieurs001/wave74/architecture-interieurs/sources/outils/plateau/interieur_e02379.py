"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02379'
SCENE='E02379'
ROW={'origin': 'E02379', 'entrance_id': '102379', 'model': 'Cite7', 'sx': '1.162222215', 'sy': '1.047548771', 'sz': '1.118103424', 'shell_width': '19.339377652', 'shell_depth': '11.449379063', 'ground_storey_height': '3.761747636', 'upper_storey_height': '3.257876678', 'storeys': '3', 'door_width': '2.626622205', 'door_height': '2.872378730', 'door_local_x': '0.000000000', 'threshold_x': '1327.560049744', 'threshold_z': '1829.425159607', 'outward_x': '-0.623606779', 'outward_z': '0.781738182'}
PROFILE=['Foyer des toupies près des carnets de jeu', 'Foyer des toupies près des carnets de jeu', 'occupants partagent jetons et lettres', 'foyer_des_toupies_près_des_carnets_de_jeu', 'jetons', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:top:ledgeropen']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
