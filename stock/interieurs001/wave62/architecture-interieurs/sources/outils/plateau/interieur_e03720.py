"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03720'
SCENE='E03720'
ROW={'origin': 'E03720', 'entrance_id': '103720', 'model': 'Cite11', 'sx': '1.100555537', 'sy': '1.157693386', 'sz': '1.231896558', 'shell_width': '18.313244134', 'shell_depth': '12.614620751', 'ground_storey_height': '4.157276949', 'upper_storey_height': '3.600426431', 'storeys': '3', 'door_width': '2.487255513', 'door_height': '3.174395265', 'door_local_x': '0.000000000', 'threshold_x': '2889.180004272', 'threshold_z': '2101.046708374', 'outward_x': '0.580276609', 'outward_z': '0.814419460'}
PROFILE=['Maison des gardes de tissus de fête de jardin', 'Maison des gardes de tissus de fête de jardin', 'occupants partagent formes et herbier', 'maison_des_gardes_de_tissus_de_fête_de_jardin', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:loom:planter']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
