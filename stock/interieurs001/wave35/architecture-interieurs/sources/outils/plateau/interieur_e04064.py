"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04064'
SCENE='E04064'
ROW={'origin': 'E04064', 'entrance_id': '104064', 'model': 'Cite8', 'sx': '1.056666690', 'sy': '1.071141005', 'sz': '1.255172402', 'shell_width': '17.582933719', 'shell_depth': '12.852965398', 'ground_storey_height': '4.101398906', 'upper_storey_height': '3.331248524', 'storeys': '2', 'door_width': '2.388066719', 'door_height': '2.937068635', 'door_local_x': '0.000000000', 'threshold_x': '1738.516859283', 'threshold_z': '2167.026534424', 'outward_x': '0.338737918', 'outward_z': '0.940880770'}
PROFILE=['Maison des lettres de jardiniers', 'Maison des lettres de jardiniers', 'occupants partagent lettres et herbier', 'maison_des_lettres_de_jardiniers', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:writingcase:herbariumopen']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
