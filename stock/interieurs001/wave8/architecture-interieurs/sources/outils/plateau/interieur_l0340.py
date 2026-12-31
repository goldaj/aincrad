"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0340'
SCENE='L0340'
ROW={'origin': 'L0340', 'entrance_id': '300340', 'model': 'Logette1', 'sx': '1.246327942', 'sy': '1.052800059', 'sz': '1.282531965', 'shell_width': '11.625747043', 'shell_depth': '8.085081510', 'ground_storey_height': '4.262787440', 'upper_storey_height': '3.485820996', 'storeys': '2', 'door_width': '2.300721381', 'door_height': '3.028905771', 'door_local_x': '-3.747708122', 'threshold_x': '3437.439322959', 'threshold_z': '3471.231018508', 'outward_x': '-0.320613073', 'outward_z': '-0.947210250'}
PROFILE=['Logette des feuilles de papier peint', 'Papiers peints', 'artisan de décors de papier inertes', 'papiers_peints', 'graphique', 'coffres', 'lettres', '5c4773', '986cb8', '85725a', 'd5b6e3', '57756b', 'atelier']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
