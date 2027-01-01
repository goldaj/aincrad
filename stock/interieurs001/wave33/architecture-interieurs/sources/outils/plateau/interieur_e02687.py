"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02687'
SCENE='E02687'
ROW={'origin': 'E02687', 'entrance_id': '102687', 'model': 'Cite2', 'sx': '1.020000000', 'sy': '1.038744092', 'sz': '0.991379321', 'shell_width': '16.972799998', 'shell_depth': '10.151724244', 'ground_storey_height': '4.187177435', 'upper_storey_height': '3.230494126', 'storeys': '2', 'door_width': '2.305200000', 'door_height': '2.848236300', 'door_local_x': '0.000000000', 'threshold_x': '3234.489317932', 'threshold_z': '1877.557351379', 'outward_x': '0.657901168', 'outward_z': '-0.753104278'}
PROFILE=['Atelier des dessins de balcons', 'Atelier des dessins de balcons', 'occupants partagent maquette et herbier', 'atelier_des_dessins_de_balcons', 'maquette', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:modelarch:planter']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
