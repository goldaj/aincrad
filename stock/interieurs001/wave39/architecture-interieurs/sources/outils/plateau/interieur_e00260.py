"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00260'
SCENE='E00260'
ROW={'origin': 'E00260', 'entrance_id': '100260', 'model': 'Cite5', 'sx': '1.048333358', 'sy': '1.114950538', 'sz': '1.159482797', 'shell_width': '17.444267085', 'shell_depth': '11.873103836', 'ground_storey_height': '4.166570159', 'upper_storey_height': '3.467496172', 'storeys': '3', 'door_width': '2.369233390', 'door_height': '3.057194374', 'door_local_x': '0.000000000', 'threshold_x': '3552.792042236', 'threshold_z': '1321.858819580', 'outward_x': '-0.112509540', 'outward_z': '0.993650645'}
PROFILE=['Atelier des repères de charpentes', 'Atelier des repères de charpentes', 'occupants partagent formes et carte', 'atelier_des_repères_de_charpentes', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:modelarch:slate']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
