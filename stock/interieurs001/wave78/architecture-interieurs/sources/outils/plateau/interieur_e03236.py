"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03236'
SCENE='E03236'
ROW={'origin': 'E03236', 'entrance_id': '103236', 'model': 'Cite5', 'sx': '0.718333312', 'sy': '0.954761446', 'sz': '1.193965566', 'shell_width': '11.953066304', 'shell_depth': '12.226207392', 'ground_storey_height': '3.567943522', 'upper_storey_height': '2.969308096', 'storeys': '3', 'door_width': '1.623433284', 'door_height': '2.617955884', 'door_local_x': '0.000000000', 'threshold_x': '4532.960017700', 'threshold_z': '1993.182565308', 'outward_x': '-0.351678271', 'outward_z': '0.936120929'}
PROFILE=['Maison des cloches de plantes et souvenirs', 'Maison des cloches de plantes et souvenirs', 'occupants partagent formes et herbier', 'maison_des_cloches_de_plantes_et_souvenirs', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bell:herbariumopen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
