"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e02860'
SCENE='E02860'
ROW={'origin': 'E02860', 'entrance_id': '102860', 'model': 'Cite1', 'sx': '1.375555603', 'sy': '1.054200172', 'sz': '0.881034470', 'shell_width': '22.889245239', 'shell_depth': '9.021792972', 'ground_storey_height': '3.939546044', 'upper_storey_height': '3.278562536', 'storeys': '3', 'door_width': '3.108755664', 'door_height': '2.890616873', 'door_local_x': '0.000000000', 'threshold_x': '4702.676809616', 'threshold_z': '1917.606216736', 'outward_x': '-0.251224766', 'outward_z': '0.967928777'}
PROFILE=['Cercle de lecture des motifs de jardins', 'Motifs de jardins', 'lecteurs des formes et décorations végétales', 'jardin_motifs', 'graphique', 'bancs', 'herbier', '3e5361', '7398c9', '6b485e', 'afbede', '617557', 'atelier']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
