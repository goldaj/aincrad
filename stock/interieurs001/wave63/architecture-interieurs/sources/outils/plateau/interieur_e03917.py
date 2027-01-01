"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03917'
SCENE='E03917'
ROW={'origin': 'E03917', 'entrance_id': '103917', 'model': 'Cite7', 'sx': '1.423888938', 'sy': '1.004740715', 'sz': '1.207758620', 'shell_width': '23.693511927', 'shell_depth': '12.367448266', 'ground_storey_height': '3.608023908', 'upper_storey_height': '3.124743624', 'storeys': '3', 'door_width': '3.217989000', 'door_height': '2.754999041', 'door_local_x': '0.000000000', 'threshold_x': '1753.798833313', 'threshold_z': '2129.292194824', 'outward_x': '-0.310676419', 'outward_z': '-0.950515735'}
PROFILE=['Foyer des fabricants de paniers de marché aux graines de jardin', 'Foyer des fabricants de paniers de marché aux graines de jardin', 'occupants partagent formes et herbier', 'foyer_des_fabricants_de_paniers_de_marché_aux_graines_de_jardin', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:braidframe:seedbox']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
