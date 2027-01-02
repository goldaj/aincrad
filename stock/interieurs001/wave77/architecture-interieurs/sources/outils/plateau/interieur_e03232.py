"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03232'
SCENE='E03232'
ROW={'origin': 'E03232', 'entrance_id': '103232', 'model': 'Cite1', 'sx': '0.711666654', 'sy': '1.024847507', 'sz': '1.050862078', 'shell_width': '11.842133114', 'shell_depth': '10.760827683', 'ground_storey_height': '3.829855135', 'upper_storey_height': '3.187275748', 'storeys': '3', 'door_width': '1.608366637', 'door_height': '2.810131866', 'door_local_x': '0.000000000', 'threshold_x': '1439.807165680', 'threshold_z': '1981.984087830', 'outward_x': '0.430668637', 'outward_z': '-0.902510125'}
PROFILE=['Atelier des chandeliers de trame ornementale', 'Atelier des chandeliers de trame ornementale', 'occupants partagent formes et graphique', 'atelier_des_chandeliers_de_trame_ornementale', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:candlestand:weavepanel']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
