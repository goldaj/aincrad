"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0065'
SCENE='L0065'
ROW={'origin': 'L0065', 'entrance_id': '300065', 'model': 'Logette4', 'sx': '1.338366151', 'sy': '1.050799966', 'sz': '1.325816393', 'shell_width': '12.484279455', 'shell_depth': '8.357946541', 'ground_storey_height': '4.254689062', 'upper_storey_height': '3.479198687', 'storeys': '3', 'door_width': '2.470623914', 'door_height': '3.023151502', 'door_local_x': '0.000000000', 'threshold_x': '3159.367449833', 'threshold_z': '4551.905273519', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette des deux jardinières de terrasse', 'Logette des deux jardinières de terrasse', 'couple prépare jardinières de fenêtre', 'terrace_garden', 'pots', 'effets', 'herbier', '375846', '6cba9d', '85566e', 'bce8de', '756956', 'vie']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
