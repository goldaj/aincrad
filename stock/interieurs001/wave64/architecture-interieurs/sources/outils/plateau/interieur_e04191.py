"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04191'
SCENE='E04191'
ROW={'origin': 'E04191', 'entrance_id': '104191', 'model': 'Cite1', 'sx': '1.066111123', 'sy': '0.992415786', 'sz': '1.174137932', 'shell_width': '17.740089082', 'shell_depth': '12.023172419', 'ground_storey_height': '3.708657791', 'upper_storey_height': '3.086413094', 'storeys': '3', 'door_width': '2.409411137', 'door_height': '2.721204085', 'door_local_x': '0.000000000', 'threshold_x': '2399.072757263', 'threshold_z': '2187.489677429', 'outward_x': '-0.565110991', 'outward_z': '0.825014889'}
PROFILE=['Foyer des fabricants de paniers de marché aux graines de printemps', 'Foyer des fabricants de paniers de marché aux graines de printemps', 'occupants partagent formes et herbier', 'foyer_des_fabricants_de_paniers_de_marché_aux_graines_de_printemps', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:braidframe:seedbox']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
