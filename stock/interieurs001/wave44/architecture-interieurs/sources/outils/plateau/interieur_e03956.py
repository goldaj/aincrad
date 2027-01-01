"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03956'
SCENE='E03956'
ROW={'origin': 'E03956', 'entrance_id': '103956', 'model': 'Cite2', 'sx': '1.021111125', 'sy': '0.956419408', 'sz': '1.246551749', 'shell_width': '16.991289124', 'shell_depth': '12.764689906', 'ground_storey_height': '3.855326635', 'upper_storey_height': '2.974464360', 'storeys': '2', 'door_width': '2.307711143', 'door_height': '2.622502018', 'door_local_x': '0.000000000', 'threshold_x': '4832.146723938', 'threshold_z': '2147.050786743', 'outward_x': '0.522796152', 'outward_z': '0.852457731'}
PROFILE=['Atelier des coffrets de pigments', 'Atelier des coffrets de pigments', 'occupants partagent formes et graphique', 'atelier_des_coffrets_de_pigments', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:memorybox:pigmenttray']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
