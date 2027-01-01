"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e02962'
SCENE='E02962'
ROW={'origin': 'E02962', 'entrance_id': '102962', 'model': 'Cite2', 'sx': '1.173333277', 'sy': '0.995104492', 'sz': '1.119827547', 'shell_width': '19.524265722', 'shell_depth': '11.467034080', 'ground_storey_height': '4.011266206', 'upper_storey_height': '3.094774969', 'storeys': '2', 'door_width': '2.651733205', 'door_height': '2.728576516', 'door_local_x': '0.000000000', 'threshold_x': '3800.875792694', 'threshold_z': '1938.368575439', 'outward_x': '-0.251900459', 'outward_z': '0.967753150'}
PROFILE=['Maison des lettres d hiver', 'Maison des lettres d hiver', 'couple prépare correspondance et lectures', 'lettres_hiver', 'lettres', 'effets', 'volumes', '735741', 'b18b5f', '9a7567', 'ded9ca', '59422f', 'shelf:writingcase:ledgeropen']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
