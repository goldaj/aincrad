"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01137'
SCENE='E01137'
ROW={'origin': 'E01137', 'entrance_id': '101137', 'model': 'Cite1', 'sx': '1.262777807', 'sy': '1.015781522', 'sz': '1.046551746', 'shell_width': '21.012622707', 'shell_depth': '10.716689876', 'ground_storey_height': '3.795975547', 'upper_storey_height': '3.159080533', 'storeys': '3', 'door_width': '2.853877844', 'door_height': '2.785272933', 'door_local_x': '0.000000000', 'threshold_x': '1451.225065308', 'threshold_z': '1572.559079285', 'outward_x': '0.568274667', 'outward_z': '0.822838929'}
PROFILE=['Bureau des pesées des herbes sèches', 'Bureau des pesées des herbes sèches', 'occupants partagent formes et herbier', 'bureau_des_pesées_des_herbes_sèches', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:scale:herbariumopen']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
