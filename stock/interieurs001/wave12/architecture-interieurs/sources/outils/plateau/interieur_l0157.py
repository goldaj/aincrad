"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0157'
SCENE='L0157'
ROW={'origin': 'L0157', 'entrance_id': '300157', 'model': 'Logette0', 'sx': '1.312682489', 'sy': '0.938499987', 'sz': '1.296627454', 'shell_width': '12.244702253', 'shell_depth': '8.173939467', 'ground_storey_height': '3.799986448', 'upper_storey_height': '3.107373457', 'storeys': '3', 'door_width': '2.423211874', 'door_height': '2.700064463', 'door_local_x': '0.000000000', 'threshold_x': '2217.971914766', 'threshold_z': '3049.514169861', 'outward_x': '0.351187742', 'outward_z': '-0.936305063'}
PROFILE=['Foyer des œuvres de couture', 'Foyer des œuvres de couture', 'couturière de motifs personnels', 'sewn_art', 'textile', 'réserve', 'cordes', '4a3654', 'b96cbd', '4e734c', 'deade0', '547568', 'vie']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
