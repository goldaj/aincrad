"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00930'
SCENE='E00930'
ROW={'origin': 'E00930', 'entrance_id': '100930', 'model': 'Cite1', 'sx': '1.359444386', 'sy': '1.093949914', 'sz': '1.146551715', 'shell_width': '22.621154589', 'shell_depth': '11.740689560', 'ground_storey_height': '4.088090829', 'upper_storey_height': '3.402184232', 'storeys': '3', 'door_width': '3.072344313', 'door_height': '2.999610664', 'door_local_x': '0.000000000', 'threshold_x': '1706.824389954', 'threshold_z': '1520.536848755', 'outward_x': '0.504979633', 'outward_z': '0.863131259'}
PROFILE=['Remise des outils de jardinage en prêt', 'Remise des outils de jardinage en prêt', 'occupants partagent herbier et formes', 'remise_des_outils_de_jardinage_en_prêt', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:rake:scale']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
