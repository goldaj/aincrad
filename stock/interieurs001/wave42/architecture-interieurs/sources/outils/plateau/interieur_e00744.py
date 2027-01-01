"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00744'
SCENE='E00744'
ROW={'origin': 'E00744', 'entrance_id': '100744', 'model': 'Cite0', 'sx': '1.355555532', 'sy': '1.062676311', 'sz': '0.837931020', 'shell_width': '22.556444059', 'shell_depth': '8.580413644', 'ground_storey_height': '4.068987593', 'upper_storey_height': '3.304923326', 'storeys': '2', 'door_width': '3.063555503', 'door_height': '2.913858443', 'door_local_x': '0.000000000', 'threshold_x': '3858.373546906', 'threshold_z': '1463.346363831', 'outward_x': '0.546248188', 'outward_z': '-0.837623374'}
PROFILE=['Atelier des cordelettes de cahiers', 'Atelier des cordelettes de cahiers', 'occupants partagent formes et lettres', 'atelier_des_cordelettes_de_cahiers', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:braidframe:bookrest']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
