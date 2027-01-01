"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04133'
SCENE='E04133'
ROW={'origin': 'E04133', 'entrance_id': '104133', 'model': 'Cite5', 'sx': '0.762222250', 'sy': '1.121139050', 'sz': '1.097413784', 'shell_width': '12.683378243', 'shell_depth': '11.237517151', 'ground_storey_height': '4.189696628', 'upper_storey_height': '3.486742444', 'storeys': '3', 'door_width': '1.722622285', 'door_height': '3.074163274', 'door_local_x': '0.000000000', 'threshold_x': '2355.034824524', 'threshold_z': '2177.072609558', 'outward_x': '-0.581129143', 'outward_z': '0.813811353'}
PROFILE=['Atelier des cahiers de jardin', 'Atelier des cahiers de jardin', 'occupants partagent volumes et herbier', 'atelier_des_cahiers_de_jardin', 'volumes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:ledgeropen:herbariumopen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
