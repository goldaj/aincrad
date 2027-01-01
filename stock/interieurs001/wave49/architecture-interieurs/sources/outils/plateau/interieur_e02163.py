"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02163'
SCENE='E02163'
ROW={'origin': 'E02163', 'entrance_id': '102163', 'model': 'Cite3', 'sx': '0.756111093', 'sy': '1.112521172', 'sz': '0.977586196', 'shell_width': '12.581688591', 'shell_depth': '10.010482651', 'ground_storey_height': '3.995063527', 'upper_storey_height': '3.459940844', 'storeys': '3', 'door_width': '1.708811071', 'door_height': '3.050533052', 'door_local_x': '0.000000000', 'threshold_x': '3863.541403351', 'threshold_z': '1789.424481506', 'outward_x': '-0.401308417', 'outward_z': '0.915942986'}
PROFILE=['Salle des dessins de signalisation', 'Salle des dessins de signalisation', 'occupants partagent graphique et carte', 'salle_des_dessins_de_signalisation', 'graphique', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:slate:routeboard']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
