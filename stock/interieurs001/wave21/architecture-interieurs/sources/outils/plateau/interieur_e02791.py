"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02791'
SCENE='E02791'
ROW={'origin': 'E02791', 'entrance_id': '102791', 'model': 'Cite9', 'sx': '1.323888913', 'sy': '1.104491353', 'sz': '0.993965548', 'shell_width': '22.029511507', 'shell_depth': '10.178207215', 'ground_storey_height': '4.127484186', 'upper_storey_height': '3.434968108', 'storeys': '3', 'door_width': '2.991988943', 'door_height': '3.028515290', 'door_local_x': '0.000000000', 'threshold_x': '1326.268479614', 'threshold_z': '1896.441696472', 'outward_x': '0.628506191', 'outward_z': '-0.777804582'}
PROFILE=['Salle des jeux de stratégie civile', 'Salle des jeux de stratégie civile', 'amis jouent sur plateau sans pari', 'strategie_plateau', 'jetons', 'effets', 'pions', '594739', '9b826b', '627e78', 'ded9ca', '44372c', 'framed:gameboard:routeboard']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
