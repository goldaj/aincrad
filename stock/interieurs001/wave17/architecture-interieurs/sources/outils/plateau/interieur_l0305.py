"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0305'
SCENE='L0305'
ROW={'origin': 'L0305', 'entrance_id': '300305', 'model': 'Logette4', 'sx': '1.282522278', 'sy': '0.982699990', 'sz': '1.261270320', 'shell_width': '11.963367811', 'shell_depth': '7.951048096', 'ground_storey_height': '3.978952261', 'upper_storey_height': '3.253719668', 'storeys': '3', 'door_width': '2.367536125', 'door_height': '2.827227872', 'door_local_x': '0.000000000', 'threshold_x': '2205.956458675', 'threshold_z': '3791.849523954', 'outward_x': '-0.707106642', 'outward_z': '-0.707106921'}
PROFILE=['Foyer des cadres de brodeuse', 'Foyer des cadres de brodeuse', 'artisan de petits cadres textiles', 'embroider_frames', 'textile', 'effets', 'cordes', '574b41', '988776', '8a815f', 'e3dac6', '463b33', 'framed:embroidery:braidframe']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
