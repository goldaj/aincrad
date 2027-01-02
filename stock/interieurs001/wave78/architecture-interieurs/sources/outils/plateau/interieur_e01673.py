"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01673'
SCENE='E01673'
ROW={'origin': 'E01673', 'entrance_id': '101673', 'model': 'Cite9', 'sx': '1.404444434', 'sy': '1.123046041', 'sz': '1.199137878', 'shell_width': '23.369955377', 'shell_depth': '12.279171874', 'ground_storey_height': '4.196823053', 'upper_storey_height': '3.492673186', 'storeys': '3', 'door_width': '3.174044420', 'door_height': '3.079392243', 'door_local_x': '0.000000000', 'threshold_x': '3376.988611908', 'threshold_z': '1692.949574585', 'outward_x': '0.219675933', 'outward_z': '0.975572901'}
PROFILE=["Maison des jardiniers de tables d'adresse", "Maison des jardiniers de tables d'adresse", 'occupants partagent herbier et jetons', "maison_des_jardiniers_de_tables_d'adresse", 'herbier', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:planter:gameboard']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
