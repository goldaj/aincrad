"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e03074'
SCENE='E03074'
ROW={'origin': 'E03074', 'entrance_id': '103074', 'model': 'Cite9', 'sx': '1.103888896', 'sy': '1.078011036', 'sz': '1.002586179', 'shell_width': '18.368711225', 'shell_depth': '10.266482478', 'ground_storey_height': '4.028527241', 'upper_storey_height': '3.352614322', 'storeys': '3', 'door_width': '2.494788904', 'door_height': '2.955906260', 'door_local_x': '0.000000000', 'threshold_x': '3807.165106354', 'threshold_z': '1960.242897034', 'outward_x': '-0.215246678', 'outward_z': '0.976559710'}
PROFILE=['Cercle des lecteurs de motifs anciens', 'Motifs anciens', "lecteurs d'ornements figuratifs", 'motifs_octogonaux', 'graphique', 'bancs', 'formes', '574b40', 'ae9979', '81617e', 'e9dac3', '648076', 'galerie']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
