"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03045'
SCENE='E03045'
ROW={'origin': 'E03045', 'entrance_id': '103045', 'model': 'Cite4', 'sx': '0.812222203', 'sy': '1.050348163', 'sz': '1.115517224', 'shell_width': '13.515377466', 'shell_depth': '11.422896373', 'ground_storey_height': '4.021783115', 'upper_storey_height': '3.266582786', 'storeys': '2', 'door_width': '1.835622180', 'door_height': '2.880054662', 'door_local_x': '0.000000000', 'threshold_x': '2653.702835693', 'threshold_z': '1953.856543884', 'outward_x': '0.588773219', 'outward_z': '0.808298272'}
PROFILE=['Foyer des soupes de plantes potagères', 'Foyer des soupes de plantes potagères', 'occupants partagent herbier et effets', 'foyer_des_soupes_de_plantes_potagères', 'herbier', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:breadboard:planter']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
