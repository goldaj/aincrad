"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0386'
SCENE='L0386'
ROW={'origin': 'L0386', 'entrance_id': '300386', 'model': 'Logette2', 'sx': '1.222018043', 'sy': '1.025599957', 'sz': '1.255694030', 'shell_width': '11.398984306', 'shell_depth': '7.915895164', 'ground_storey_height': '4.152654224', 'upper_storey_height': '3.395761456', 'storeys': '3', 'door_width': '2.255845308', 'door_height': '2.950651075', 'door_local_x': '3.674608256', 'threshold_x': '3513.591663569', 'threshold_z': '2763.569699899', 'outward_x': '0.207569818', 'outward_z': '0.978220206'}
PROFILE=['Logette des petits porte-lanternes', 'Porte-lanternes', 'artisan de supports de luminaires inertes', 'porte_lanternes', 'lanternes', 'coffres', 'formes', '6c4266', 'c775a9', '919c6b', 'e3b6d4', '566d75', 'atelier']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
