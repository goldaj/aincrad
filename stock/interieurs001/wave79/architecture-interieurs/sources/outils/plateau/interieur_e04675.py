"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04675'
SCENE='E04675'
ROW={'origin': 'E04675', 'entrance_id': '104675', 'model': 'Cite1', 'sx': '1.081666674', 'sy': '1.102501392', 'sz': '1.042241385', 'shell_width': '17.998933460', 'shell_depth': '10.672551778', 'ground_storey_height': '4.120047703', 'upper_storey_height': '3.428779330', 'storeys': '3', 'door_width': '2.444566684', 'door_height': '3.023058818', 'door_local_x': '0.000000000', 'threshold_x': '995.234721375', 'threshold_z': '2258.258932800', 'outward_x': '0.611803193', 'outward_z': '-0.791010021'}
PROFILE=['Remise des époussettes de semences', 'Remise des époussettes de semences', 'occupants partagent effets et herbier', 'remise_des_époussettes_de_semences', 'effets', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:duster:seedbox']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
