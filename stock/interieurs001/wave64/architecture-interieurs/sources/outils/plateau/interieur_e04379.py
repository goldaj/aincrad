"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04379'
SCENE='E04379'
ROW={'origin': 'E04379', 'entrance_id': '104379', 'model': 'Cite3', 'sx': '0.760555561', 'sy': '1.031739354', 'sz': '0.996551705', 'shell_width': '12.655644538', 'shell_depth': '10.204689460', 'ground_storey_height': '3.704976021', 'upper_storey_height': '3.208709391', 'storeys': '3', 'door_width': '1.718855568', 'door_height': '2.829029309', 'door_local_x': '0.000000000', 'threshold_x': '2232.449275513', 'threshold_z': '2218.527244873', 'outward_x': '-0.595944597', 'outward_z': '0.803025552'}
PROFILE=['Atelier des supports de notices de fête de printemps', 'Atelier des supports de notices de fête de printemps', 'occupants partagent lettres et herbier', 'atelier_des_supports_de_notices_de_fête_de_printemps', 'lettres', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:rack:herbariumopen']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
