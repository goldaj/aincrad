"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01317'
SCENE='E01317'
ROW={'origin': 'E01317', 'entrance_id': '101317', 'model': 'Cite10', 'sx': '0.763333325', 'sy': '1.022058964', 'sz': '1.075000001', 'shell_width': '12.701866520', 'shell_depth': '11.008000007', 'ground_storey_height': '4.119919683', 'upper_storey_height': '3.178603377', 'storeys': '2', 'door_width': '1.725133313', 'door_height': '2.802485679', 'door_local_x': '0.000000000', 'threshold_x': '3872.349724426', 'threshold_z': '1616.748233032', 'outward_x': '-0.626875825', 'outward_z': '0.779119182'}
PROFILE=['Atelier des peignes de famille', 'Atelier des peignes de famille', 'occupants partagent formes et souvenirs', 'atelier_des_peignes_de_famille', 'formes', 'effets', 'souvenirs', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:comb:memorybox']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
