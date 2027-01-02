"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02806'
SCENE='E02806'
ROW={'origin': 'E02806', 'entrance_id': '102806', 'model': 'Cite7', 'sx': '1.313333298', 'sy': '1.083922505', 'sz': '1.208620668', 'shell_width': '21.853866074', 'shell_depth': '12.376275638', 'ground_storey_height': '3.892365717', 'upper_storey_height': '3.370998992', 'storeys': '3', 'door_width': '2.968133253', 'door_height': '2.972115510', 'door_local_x': '0.000000000', 'threshold_x': '996.498237305', 'threshold_z': '1897.051233521', 'outward_x': '-0.477005380', 'outward_z': '-0.878900374'}
PROFILE=['Maison des cloches de serre de lecture', 'Maison des cloches de serre de lecture', 'occupants partagent formes et herbier', 'maison_des_cloches_de_serre_de_lecture', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:bell:herbariumopen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
