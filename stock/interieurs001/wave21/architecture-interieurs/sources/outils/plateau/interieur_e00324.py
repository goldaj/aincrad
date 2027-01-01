"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00324'
SCENE='E00324'
ROW={'origin': 'E00324', 'entrance_id': '100324', 'model': 'Cite7', 'sx': '1.243888875', 'sy': '1.005528450', 'sz': '1.116379331', 'shell_width': '20.698310877', 'shell_depth': '11.431724353', 'ground_storey_height': '3.610852664', 'upper_storey_height': '3.127193480', 'storeys': '3', 'door_width': '2.811188857', 'door_height': '2.757159010', 'door_local_x': '0.000000000', 'threshold_x': '3168.037704315', 'threshold_z': '1331.557625732', 'outward_x': '0.386228040', 'outward_z': '-0.922403329'}
PROFILE=['Atelier des tuiles d ornement', 'Atelier des tuiles d ornement', 'apprentis préparent petits échantillons de revêtement', 'tuiles_ornement', 'formes', 'effets', 'graphique', '594739', '9b826b', '9a7567', 'ded9ca', '44372c', 'lowcase:tilemodel:pigmenttray']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
