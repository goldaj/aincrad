"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00295'
SCENE='E00295'
ROW={'origin': 'E00295', 'entrance_id': '100295', 'model': 'Cite0', 'sx': '1.040555578', 'sy': '1.028855681', 'sz': '1.144827606', 'shell_width': '17.314844823', 'shell_depth': '11.723034680', 'ground_storey_height': '3.939488404', 'upper_storey_height': '3.199741169', 'storeys': '2', 'door_width': '2.351655607', 'door_height': '2.821122278', 'door_local_x': '0.000000000', 'threshold_x': '3134.937142029', 'threshold_z': '1321.354586487', 'outward_x': '-0.582264861', 'outward_z': '-0.812999158'}
PROFILE=['Salle de briefing des guides de jardins', 'Salle de briefing des guides de jardins', 'occupants partagent carte et herbier', 'salle_de_briefing_des_guides_de_jardins', 'carte', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:routeboard:herbariumopen']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
