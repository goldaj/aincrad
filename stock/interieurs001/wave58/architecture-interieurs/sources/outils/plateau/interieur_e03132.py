"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03132'
SCENE='E03132'
ROW={'origin': 'E03132', 'entrance_id': '103132', 'model': 'Cite11', 'sx': '0.724444435', 'sy': '1.163619399', 'sz': '1.138793116', 'shell_width': '12.054755390', 'shell_depth': '11.661241508', 'ground_storey_height': '4.178557262', 'upper_storey_height': '3.618856331', 'storeys': '3', 'door_width': '1.637244422', 'door_height': '3.190644392', 'door_local_x': '0.000000000', 'threshold_x': '2595.956977844', 'threshold_z': '1972.203214417', 'outward_x': '0.620326747', 'outward_z': '0.784343501'}
PROFILE=['Foyer des fabricants de paniers de marché aux fleurs', 'Foyer des fabricants de paniers de marché aux fleurs', 'occupants partagent formes et herbier', 'foyer_des_fabricants_de_paniers_de_marché_aux_fleurs', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:planter']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
