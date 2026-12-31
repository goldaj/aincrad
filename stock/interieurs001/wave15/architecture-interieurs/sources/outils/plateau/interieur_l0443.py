"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0443'
SCENE='L0443'
ROW={'origin': 'L0443', 'entrance_id': '300443', 'model': 'Logette0', 'sx': '1.142736807', 'sy': '0.941900015', 'sz': '1.144610334', 'shell_width': '10.659448934', 'shell_depth': '7.215623545', 'ground_storey_height': '3.813753160', 'upper_storey_height': '3.118630949', 'storeys': '3', 'door_width': '2.109492145', 'door_height': '2.709846343', 'door_local_x': '0.000000000', 'threshold_x': '2393.529507845', 'threshold_z': '3868.853935982', 'outward_x': '-0.382683059', 'outward_z': '0.923879687'}
PROFILE=['Foyer des invitations dessinées', 'Foyer des invitations dessinées', 'couple prépare invitations décoratives', 'drawn_invites', 'lettres', 'effets', 'graphique', '594739', '9b826b', '6f728a', 'ded9ca', '44372c', 'desk:pigmenttray:quillstand']
INDEX=12
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
