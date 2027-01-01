"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04754'
SCENE='E04754'
ROW={'origin': 'E04754', 'entrance_id': '104754', 'model': 'Cite8', 'sx': '1.065555581', 'sy': '1.092712760', 'sz': '1.052586178', 'shell_width': '17.730844873', 'shell_depth': '10.778482459', 'ground_storey_height': '4.183997158', 'upper_storey_height': '3.398336684', 'storeys': '2', 'door_width': '2.408155614', 'door_height': '2.996218388', 'door_local_x': '0.000000000', 'threshold_x': '1007.223724060', 'threshold_z': '2279.865594482', 'outward_x': '-0.565254979', 'outward_z': '0.824916243'}
PROFILE=['Atelier des navettes ornées', 'Atelier des navettes ornées', 'occupants partagent formes et graphique', 'atelier_des_navettes_ornées', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:shuttle:top']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
