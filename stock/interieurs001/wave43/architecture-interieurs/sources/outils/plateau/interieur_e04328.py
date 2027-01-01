"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04328'
SCENE='E04328'
ROW={'origin': 'E04328', 'entrance_id': '104328', 'model': 'Cite9', 'sx': '1.133333362', 'sy': '1.013315082', 'sz': '1.063793076', 'shell_width': '18.858667139', 'shell_depth': '10.893241095', 'ground_storey_height': '3.786758460', 'upper_storey_height': '3.151409904', 'storeys': '3', 'door_width': '2.561333397', 'door_height': '2.778509954', 'door_local_x': '0.000000000', 'threshold_x': '1818.165910950', 'threshold_z': '2201.557016602', 'outward_x': '-0.307356611', 'outward_z': '-0.951594406'}
PROFILE=['Cercle des apprentis horticulteurs', 'Cercle des apprentis horticulteurs', 'occupants partagent herbier et graphique', 'cercle_des_apprentis_horticulteurs', 'herbier', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:planter:herbariumopen']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
