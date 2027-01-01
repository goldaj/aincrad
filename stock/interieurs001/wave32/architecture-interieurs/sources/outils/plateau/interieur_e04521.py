"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04521'
SCENE='E04521'
ROW={'origin': 'E04521', 'entrance_id': '104521', 'model': 'Cite6', 'sx': '1.241111075', 'sy': '0.994033813', 'sz': '0.986206919', 'shell_width': '20.652088280', 'shell_depth': '10.098758854', 'ground_storey_height': '4.006950302', 'upper_storey_height': '3.091445160', 'storeys': '2', 'door_width': '2.804911028', 'door_height': '2.725640717', 'door_local_x': '0.000000000', 'threshold_x': '1793.069920349', 'threshold_z': '2242.585385742', 'outward_x': '0.352495055', 'outward_z': '0.935813676'}
PROFILE=['Cercle des notes de proportion', 'Cercle des notes de proportion', 'occupants partagent plans et volumes', 'cercle_des_notes_de_proportion', 'plans', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:measure:quillstand']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
