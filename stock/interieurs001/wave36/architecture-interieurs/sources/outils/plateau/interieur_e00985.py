"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00985'
SCENE='E00985'
ROW={'origin': 'E00985', 'entrance_id': '100985', 'model': 'Cite0', 'sx': '1.389444420', 'sy': '1.090154886', 'sz': '1.003448253', 'shell_width': '23.120355151', 'shell_depth': '10.275310113', 'ground_storey_height': '4.174203059', 'upper_storey_height': '3.390381696', 'storeys': '2', 'door_width': '3.140144389', 'door_height': '2.989204698', 'door_local_x': '0.000000000', 'threshold_x': '1721.279810944', 'threshold_z': '1534.508887024', 'outward_x': '0.437900476', 'outward_z': '0.899023455'}
PROFILE=['Cercle des jeux de toupies', 'Cercle des jeux de toupies', 'occupants partagent jetons et graphique', 'cercle_des_jeux_de_toupies', 'jetons', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:top:scale']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
