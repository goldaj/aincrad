"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00470'
SCENE='E00470'
ROW={'origin': 'E00470', 'entrance_id': '100470', 'model': 'Cite2', 'sx': '1.189444465', 'sy': '1.037140846', 'sz': '1.125862036', 'shell_width': '19.792355900', 'shell_depth': '11.528827247', 'ground_storey_height': '4.180714751', 'upper_storey_height': '3.225508032', 'storeys': '2', 'door_width': '2.688144491', 'door_height': '2.843840200', 'door_local_x': '0.000000000', 'threshold_x': '2488.368302002', 'threshold_z': '1378.900922852', 'outward_x': '0.556585647', 'outward_z': '-0.830790237'}
PROFILE=['Maison des comptables de semis', 'Maison des comptables de semis', 'occupants partagent herbier et lettres', 'maison_des_comptables_de_semis', 'herbier', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:scale:seedbox']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
