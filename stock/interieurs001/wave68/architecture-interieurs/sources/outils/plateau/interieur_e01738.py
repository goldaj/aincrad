"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01738'
SCENE='E01738'
ROW={'origin': 'E01738', 'entrance_id': '101738', 'model': 'Cite1', 'sx': '0.954444451', 'sy': '0.999161243', 'sz': '1.221551661', 'shell_width': '15.881955664', 'shell_depth': '12.508689007', 'ground_storey_height': '3.733865567', 'upper_storey_height': '3.107391467', 'storeys': '3', 'door_width': '2.157044459', 'door_height': '2.739700130', 'door_local_x': '0.000000000', 'threshold_x': '2990.531277161', 'threshold_z': '1704.536043091', 'outward_x': '-0.537005157', 'outward_z': '0.843578960'}
PROFILE=['Cabinet des ingénieurs de passerelles en fibre', 'Cabinet des ingénieurs de passerelles en fibre', 'occupants partagent graphique et formes', 'cabinet_des_ingénieurs_de_passerelles_en_fibre', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:bridge:weavepanel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
