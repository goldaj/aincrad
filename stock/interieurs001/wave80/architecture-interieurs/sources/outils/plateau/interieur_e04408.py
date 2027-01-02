"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04408'
SCENE='E04408'
ROW={'origin': 'E04408', 'entrance_id': '104408', 'model': 'Cite1', 'sx': '1.435555571', 'sy': '1.016988635', 'sz': '1.156896557', 'shell_width': '23.887644696', 'shell_depth': '11.846620741', 'ground_storey_height': '3.800486529', 'upper_storey_height': '3.162834655', 'storeys': '3', 'door_width': '3.244355590', 'door_height': '2.788582837', 'door_local_x': '0.000000000', 'threshold_x': '2809.782313843', 'threshold_z': '2224.889309998', 'outward_x': '0.650376554', 'outward_z': '0.759611965'}
PROFILE=['Remise des époussettes de semis de serre', 'Remise des époussettes de semis de serre', 'occupants partagent effets et herbier', 'remise_des_époussettes_de_semis_de_serre', 'effets', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:duster:seedbox']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
