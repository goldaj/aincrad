"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00367'
SCENE='E00367'
ROW={'origin': 'E00367', 'entrance_id': '100367', 'model': 'Cite3', 'sx': '0.970000023', 'sy': '1.163547516', 'sz': '0.931896543', 'shell_width': '16.140800388', 'shell_depth': '9.542620598', 'ground_storey_height': '4.178299129', 'upper_storey_height': '3.618632774', 'storeys': '3', 'door_width': '2.192200053', 'door_height': '3.190447289', 'door_local_x': '0.000000000', 'threshold_x': '2330.379386902', 'threshold_z': '1348.348937073', 'outward_x': '0.563670236', 'outward_z': '-0.825999918'}
PROFILE=['Cercle des jardiniers de fenêtres', 'Cercle des jardiniers de fenêtres', 'occupants partagent herbier et formes', 'cercle_des_jardiniers_de_fenêtres', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:rake:planter']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
