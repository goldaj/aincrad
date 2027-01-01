"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02966'
SCENE='E02966'
ROW={'origin': 'E02966', 'entrance_id': '102966', 'model': 'Cite9', 'sx': '1.332222212', 'sy': '0.971440732', 'sz': '0.930172416', 'shell_width': '22.168177615', 'shell_depth': '9.524965544', 'ground_storey_height': '3.630274017', 'upper_storey_height': '3.021180678', 'storeys': '3', 'door_width': '3.010822200', 'door_height': '2.663690488', 'door_local_x': '0.000000000', 'threshold_x': '944.720594635', 'threshold_z': '1929.476032104', 'outward_x': '0.457873931', 'outward_z': '-0.889017133'}
PROFILE=['Atelier des mesures de seuils', 'Atelier des mesures de seuils', 'occupants partagent formes et carte', 'atelier_des_mesures_de_seuils', 'formes', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:measure:routeboard']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
