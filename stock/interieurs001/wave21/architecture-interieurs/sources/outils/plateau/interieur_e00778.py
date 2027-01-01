"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00778'
SCENE='E00778'
ROW={'origin': 'E00778', 'entrance_id': '100778', 'model': 'Cite3', 'sx': '1.297777835', 'sy': '1.144062996', 'sz': '0.926724113', 'shell_width': '21.595023175', 'shell_depth': '9.489654917', 'ground_storey_height': '4.108330218', 'upper_storey_height': '3.558035917', 'storeys': '3', 'door_width': '2.932977907', 'door_height': '3.137020735', 'door_local_x': '0.000000000', 'threshold_x': '2200.722558918', 'threshold_z': '1472.122145996', 'outward_x': '-0.054253089', 'outward_z': '-0.998527217'}
PROFILE=['Cercle des herbiers de saison', 'Cercle des herbiers de saison', 'habitants classent feuilles et boutures', 'herbiers_saison', 'herbier', 'effets', 'volumes', '594739', '9b826b', '627e78', 'ded9ca', '44372c', 'lowcase:herbariumopen:seedbox']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
