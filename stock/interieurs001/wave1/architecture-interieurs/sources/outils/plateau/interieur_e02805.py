"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e02805'
SCENE='E02805'
ROW={'origin': 'E02805', 'entrance_id': '102805', 'model': 'Cite9', 'sx': '1.398888913', 'sy': '0.968321145', 'sz': '0.972413792', 'shell_width': '23.277511517', 'shell_depth': '9.957517226', 'ground_storey_height': '3.618616117', 'upper_storey_height': '3.011478760', 'storeys': '3', 'door_width': '3.161488944', 'door_height': '2.655136578', 'door_local_x': '0.000000000', 'threshold_x': '1995.986773148', 'threshold_z': '1907.322683105', 'outward_x': '-0.223590346', 'outward_z': '0.974683209'}
PROFILE=['Cercle de danse des apprentis', 'Danse', 'petit groupe de danseurs', 'barre', 'rubans', 'bancs', 'chaussons', '614635', 'c89b73', '8b5555', 'e7cda5', '4e625d', 'parvis']
INDEX=10
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
