"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01510'
SCENE='E01510'
ROW={'origin': 'E01510', 'entrance_id': '101510', 'model': 'Cite3', 'sx': '0.902222238', 'sy': '1.133311152', 'sz': '0.983620674', 'shell_width': '15.012978041', 'shell_depth': '10.072275703', 'ground_storey_height': '4.069720348', 'upper_storey_height': '3.524597684', 'storeys': '3', 'door_width': '2.039022258', 'door_height': '3.107539180', 'door_local_x': '0.000000000', 'threshold_x': '3117.926008301', 'threshold_z': '1659.642633057', 'outward_x': '-0.513091876', 'outward_z': '0.858333692'}
PROFILE=['Atelier des cloches pour maisons de lecture', 'Atelier des cloches pour maisons de lecture', 'occupants partagent lettres et formes', 'atelier_des_cloches_pour_maisons_de_lecture', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:bell:quillstand']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
