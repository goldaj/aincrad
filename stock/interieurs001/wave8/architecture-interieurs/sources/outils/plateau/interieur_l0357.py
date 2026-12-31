"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0357'
SCENE='L0357'
ROW={'origin': 'L0357', 'entrance_id': '300357', 'model': 'Logette1', 'sx': '1.248135747', 'sy': '1.067499995', 'sz': '1.269029058', 'shell_width': '11.642610252', 'shell_depth': '7.999959180', 'ground_storey_height': '4.322307481', 'upper_storey_height': '3.534492484', 'storeys': '2', 'door_width': '2.304058590', 'door_height': '3.071197486', 'door_local_x': '-3.753144192', 'threshold_x': '3485.573937646', 'threshold_z': '2687.754853118', 'outward_x': '-0.128622349', 'outward_z': '-0.991693648'}
PROFILE=['Atelier des étuis et fils de couture', 'Fils de couture', 'artisan d’étuis à matériel textile', 'fils_etuis', 'etuis', 'réserve', 'textile', '573c61', 'b171bf', '908662', 'e0b6e3', '577572', 'atelier']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
