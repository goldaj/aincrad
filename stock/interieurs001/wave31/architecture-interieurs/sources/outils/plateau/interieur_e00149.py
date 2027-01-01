"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00149'
SCENE='E00149'
ROW={'origin': 'E00149', 'entrance_id': '100149', 'model': 'Cite7', 'sx': '1.085555552', 'sy': '1.054257512', 'sz': '0.825862076', 'shell_width': '18.063644391', 'shell_depth': '8.456827656', 'ground_storey_height': '3.785838726', 'upper_storey_height': '3.278740863', 'storeys': '3', 'door_width': '2.453355548', 'door_height': '2.890774098', 'door_local_x': '0.000000000', 'threshold_x': '2505.200041962', 'threshold_z': '1266.663715210', 'outward_x': '0.579423422', 'outward_z': '-0.815026686'}
PROFILE=['Atelier des maquettes de petits porches', 'Atelier des maquettes de petits porches', 'occupants partagent maquette et plans', 'atelier_des_maquettes_de_petits_porches', 'maquette', 'effets', 'plans', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:modelarch:measure']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
