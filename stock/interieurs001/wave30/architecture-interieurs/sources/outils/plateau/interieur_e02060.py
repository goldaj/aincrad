"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02060'
SCENE='E02060'
ROW={'origin': 'E02060', 'entrance_id': '102060', 'model': 'Cite8', 'sx': '0.731666675', 'sy': '0.963502109', 'sz': '0.903448264', 'shell_width': '12.174933472', 'shell_depth': '9.251310222', 'ground_storey_height': '3.689249576', 'upper_storey_height': '2.996491559', 'storeys': '2', 'door_width': '1.653566686', 'door_height': '2.641922783', 'door_local_x': '0.000000000', 'threshold_x': '4085.544370651', 'threshold_z': '1772.159086609', 'outward_x': '-0.273623482', 'outward_z': '0.961836883'}
PROFILE=['Maison des tissus de saison', 'Maison des tissus de saison', 'occupants partagent textile et formes', 'maison_des_tissus_de_saison', 'textile', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:weavepanel:sewingbox']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
