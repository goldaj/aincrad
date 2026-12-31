"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l1196'
SCENE='L1196'
ROW={'origin': 'L1196', 'entrance_id': '301196', 'model': 'Logette0', 'sx': '1.594691157', 'sy': '1.067899942', 'sz': '1.521617770', 'shell_width': '14.875279116', 'shell_depth': '9.592278423', 'ground_storey_height': '4.323926867', 'upper_storey_height': '3.535816709', 'storeys': '3', 'door_width': '2.943799876', 'door_height': '3.072348134', 'door_local_x': '0.000000000', 'threshold_x': '3097.136227102', 'threshold_z': '3742.979980563', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Atelier des figurines à motifs', 'Figurines à motifs', 'artisan de figurines ornementales', 'figurines_motifs', 'pions', 'coffres', 'formes', '634c3d', 'b09468', '6b9c82', 'e3d0b6', '665675', 'atelier']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
