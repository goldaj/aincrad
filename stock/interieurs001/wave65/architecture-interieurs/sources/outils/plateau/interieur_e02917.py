"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02917'
SCENE='E02917'
ROW={'origin': 'E02917', 'entrance_id': '102917', 'model': 'Cite3', 'sx': '0.983888860', 'sy': '1.012426138', 'sz': '0.875000011', 'shell_width': '16.371910635', 'shell_depth': '8.960000115', 'ground_storey_height': '3.635622261', 'upper_storey_height': '3.148645289', 'storeys': '3', 'door_width': '2.223588824', 'door_height': '2.776072470', 'door_local_x': '0.000000000', 'threshold_x': '3915.581250763', 'threshold_z': '1929.461731567', 'outward_x': '-0.218483893', 'outward_z': '0.975840555'}
PROFILE=['Salle des dessins de carreaux de jardin nocturne', 'Salle des dessins de carreaux de jardin nocturne', 'occupants partagent graphique et herbier', 'salle_des_dessins_de_carreaux_de_jardin_nocturne', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:slate:rake']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
