"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e02449'
SCENE='E02449'
ROW={'origin': 'E02449', 'entrance_id': '102449', 'model': 'Cite9', 'sx': '0.765000024', 'sy': '1.003745317', 'sz': '0.997413793', 'shell_width': '12.729600400', 'shell_depth': '10.213517238', 'ground_storey_height': '3.750996251', 'upper_storey_height': '3.121647937', 'storeys': '3', 'door_width': '1.728900054', 'door_height': '2.752269660', 'door_local_x': '0.000000000', 'threshold_x': '1248.212798462', 'threshold_z': '1840.391727905', 'outward_x': '-0.663273376', 'outward_z': '0.748377197'}
PROFILE=['Maison des apprentis de calligraphie', 'Calligraphie', 'apprentis des signes figuratifs', 'calligraphie_travail', 'lettres', 'bancs', 'plumes', '6b4935', 'af8f68', '5a6f7a', 'eddac0', '715649', 'atelier']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
