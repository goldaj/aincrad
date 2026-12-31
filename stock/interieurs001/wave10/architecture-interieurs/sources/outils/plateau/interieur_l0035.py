"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0035'
SCENE='L0035'
ROW={'origin': 'L0035', 'entrance_id': '300035', 'model': 'Logette4', 'sx': '1.364839709', 'sy': '1.013800025', 'sz': '1.318958313', 'shell_width': '12.731224810', 'shell_depth': '8.314713205', 'ground_storey_height': '4.104876301', 'upper_storey_height': '3.356691883', 'storeys': '3', 'door_width': '2.519494104', 'door_height': '2.916702672', 'door_local_x': '0.000000000', 'threshold_x': '2220.791502250', 'threshold_z': '2484.577151221', 'outward_x': '0.707106912', 'outward_z': '-0.707106650'}
PROFILE=['Logette du voisin lecteur', 'Voisin lecteur', 'petit cercle de lecture de quartier', 'reading_nook', 'volumes', 'livres', 'lettres', '57473d', '9e8262', '546f7a', 'e3d1b6', '635475', 'vie']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
