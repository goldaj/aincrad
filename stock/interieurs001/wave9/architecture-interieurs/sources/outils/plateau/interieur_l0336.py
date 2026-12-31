"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0336'
SCENE='L0336'
ROW={'origin': 'L0336', 'entrance_id': '300336', 'model': 'Logette5', 'sx': '1.281103463', 'sy': '0.964999974', 'sz': '1.248800556', 'shell_width': '11.950133106', 'shell_depth': '7.872438707', 'ground_storey_height': '3.907284894', 'upper_storey_height': '3.195114913', 'storeys': '2', 'door_width': '2.364916993', 'door_height': '2.776304925', 'door_local_x': '3.852278114', 'threshold_x': '3140.656424503', 'threshold_z': '2894.104066169', 'outward_x': '-0.966644867', 'outward_z': '-0.256120480'}
PROFILE=['Logette : Godets de peinture', 'Godets de peinture', 'artisan voisin spécialisé en godets de peinture', 'pigmenttray', 'formes', 'réserve', 'lettres', '654a6f', 'ab75bd', '91a16a', 'dbb6e3', '54756a', 'atelier']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
