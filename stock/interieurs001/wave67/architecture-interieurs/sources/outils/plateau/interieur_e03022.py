"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03022'
SCENE='E03022'
ROW={'origin': 'E03022', 'entrance_id': '103022', 'model': 'Cite0', 'sx': '0.857222232', 'sy': '1.088060617', 'sz': '1.148275878', 'shell_width': '14.264177935', 'shell_depth': '11.758344988', 'ground_storey_height': '4.166184104', 'upper_storey_height': '3.383868520', 'storeys': '2', 'door_width': '1.937322244', 'door_height': '2.983462213', 'door_local_x': '0.000000000', 'threshold_x': '2266.772394714', 'threshold_z': '1938.785684509', 'outward_x': '0.551500271', 'outward_z': '-0.834174713'}
PROFILE=['Maison des jardiniers de réserves de graines de cour', 'Maison des jardiniers de réserves de graines de cour', 'occupants partagent herbier et formes', 'maison_des_jardiniers_de_réserves_de_graines_de_cour', 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:seedbox:bell']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
