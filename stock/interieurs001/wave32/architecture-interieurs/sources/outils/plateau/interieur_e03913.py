"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03913'
SCENE='E03913'
ROW={'origin': 'E03913', 'entrance_id': '103913', 'model': 'Cite7', 'sx': '1.027222212', 'sy': '1.080606222', 'sz': '0.917241402', 'shell_width': '17.092977604', 'shell_depth': '9.392551953', 'ground_storey_height': '3.880456944', 'upper_storey_height': '3.360685351', 'storeys': '3', 'door_width': '2.321522199', 'door_height': '2.963022261', 'door_local_x': '0.000000000', 'threshold_x': '1449.165164948', 'threshold_z': '2129.949980774', 'outward_x': '0.397147889', 'outward_z': '-0.917754626'}
PROFILE=['Atelier des plans de jardins', 'Atelier des plans de jardins', 'occupants partagent carte et herbier', 'atelier_des_plans_de_jardins', 'carte', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:routeboard:rake']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
