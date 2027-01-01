"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02050'
SCENE='E02050'
ROW={'origin': 'E02050', 'entrance_id': '102050', 'model': 'Cite0', 'sx': '1.422222270', 'sy': '1.013784528', 'sz': '1.180172384', 'shell_width': '23.665778569', 'shell_depth': '12.084965211', 'ground_storey_height': '3.881780957', 'upper_storey_height': '3.152869881', 'storeys': '2', 'door_width': '3.214222330', 'door_height': '2.779797175', 'door_local_x': '0.000000000', 'threshold_x': '3264.894829941', 'threshold_z': '1760.138551025', 'outward_x': '-0.172960608', 'outward_z': '-0.984928743'}
PROFILE=['Maison des modèles de seuils et arcs', 'Maison des modèles de seuils et arcs', 'occupants partagent maquette et formes', 'modèles_de_seuils_et_arcs', 'maquette', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:modelarch:tilemodel']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
