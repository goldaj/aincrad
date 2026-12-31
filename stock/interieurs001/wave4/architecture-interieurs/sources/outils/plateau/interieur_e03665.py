"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e03665'
SCENE='E03665'
ROW={'origin': 'E03665', 'entrance_id': '103665', 'model': 'Cite8', 'sx': '1.324444429', 'sy': '1.083905935', 'sz': '0.989655148', 'shell_width': '22.038755305', 'shell_depth': '10.134068712', 'ground_storey_height': '4.150275826', 'upper_storey_height': '3.370947459', 'storeys': '2', 'door_width': '2.993244410', 'door_height': '2.972070075', 'door_local_x': '0.000000000', 'threshold_x': '3938.077303314', 'threshold_z': '2078.169374084', 'outward_x': '0.230389426', 'outward_z': '-0.973098511'}
PROFILE=['Foyer des voisins de réunions calmes', 'Réunions calmes', 'voisins qui se réunissent en petits groupes', 'reunion_bancs', 'tasses', 'banquettes', 'lettres', '665447', 'ab946e', '758565', 'e2d7b7', '946a50', 'salon']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
