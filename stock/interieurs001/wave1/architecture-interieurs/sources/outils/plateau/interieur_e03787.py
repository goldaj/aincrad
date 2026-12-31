"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03787'
SCENE='E03787'
ROW={'origin': 'E03787', 'entrance_id': '103787', 'model': 'Cite6', 'sx': '1.187222263', 'sy': '1.216505170', 'sz': '0.871551720', 'shell_width': '19.755378459', 'shell_depth': '8.924689616', 'ground_storey_height': '4.903732340', 'upper_storey_height': '3.783331078', 'storeys': '2', 'door_width': '2.683122315', 'door_height': '3.335657176', 'door_local_x': '0.000000000', 'threshold_x': '3076.262313538', 'threshold_z': '2112.923858032', 'outward_x': '-0.302037133', 'outward_z': '0.953296161'}
PROFILE=['Logis des gardiens de carnets', 'Gardiens de carnets', 'voyageurs qui entretiennent leurs journaux', 'table', 'manuscrit', 'lits', 'souvenirs', '594a40', '957e61', '63756b', 'e0c9a7', '805961', 'cabinet']
INDEX=24
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
