"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01055'
SCENE='E01055'
ROW={'origin': 'E01055', 'entrance_id': '101055', 'model': 'Cite2', 'sx': '1.274444409', 'sy': '1.029904485', 'sz': '0.863793103', 'shell_width': '21.206754963', 'shell_depth': '8.845241378', 'ground_storey_height': '4.151544978', 'upper_storey_height': '3.203002948', 'storeys': '2', 'door_width': '2.880244364', 'door_height': '2.823998097', 'door_local_x': '0.000000000', 'threshold_x': '3899.605256195', 'threshold_z': '1543.232207031', 'outward_x': '0.568705449', 'outward_z': '-0.822541252'}
PROFILE=['Salle des dessins de jardin', 'Salle des dessins de jardin', 'occupants partagent graphique et herbier', 'salle_des_dessins_de_jardin', 'graphique', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:slate:rake']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
