"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02897'
SCENE='E02897'
ROW={'origin': 'E02897', 'entrance_id': '102897', 'model': 'Cite0', 'sx': '0.699444464', 'sy': '1.095693111', 'sz': '0.820689636', 'shell_width': '11.638755886', 'shell_depth': '8.403861878', 'ground_storey_height': '4.195408924', 'upper_storey_height': '3.407605577', 'storeys': '2', 'door_width': '1.580744489', 'door_height': '3.004390512', 'door_local_x': '0.000000000', 'threshold_x': '2948.008478966', 'threshold_z': '1924.044553833', 'outward_x': '0.059132146', 'outward_z': '0.998250164'}
PROFILE=['Cercle des notes de couture', 'Cercle des notes de couture', 'occupants partagent textile et volumes', 'cercle_des_notes_de_couture', 'textile', 'effets', 'volumes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:weavepanel:quillstand']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
