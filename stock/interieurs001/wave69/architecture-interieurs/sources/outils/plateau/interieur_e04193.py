"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04193'
SCENE='E04193'
ROW={'origin': 'E04193', 'entrance_id': '104193', 'model': 'Cite0', 'sx': '1.140555528', 'sy': '1.051288128', 'sz': '1.112069012', 'shell_width': '18.978843990', 'shell_depth': '11.387586684', 'ground_storey_height': '4.025382242', 'upper_storey_height': '3.269506078', 'storeys': '2', 'door_width': '2.577655494', 'door_height': '2.882632047', 'door_local_x': '0.000000000', 'threshold_x': '1731.511447906', 'threshold_z': '2177.318174438', 'outward_x': '-0.282508891', 'outward_z': '-0.959264680'}
PROFILE=['Salle des goûters des apprentis copistes', 'Salle des goûters des apprentis copistes', 'occupants partagent lettres et effets', 'salle_des_goûters_des_apprentis_copistes', 'lettres', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:breadboard:writingcase']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
