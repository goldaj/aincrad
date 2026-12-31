"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9 import construire as build,lancer
CLE='l0113'
SCENE='L0113'
ROW={'origin': 'L0113', 'entrance_id': '300113', 'model': 'Logette3', 'sx': '1.306709331', 'sy': '0.951799989', 'sz': '1.324681004', 'shell_width': '12.188984640', 'shell_depth': '8.350789051', 'ground_storey_height': '3.853838154', 'upper_storey_height': '3.151409763', 'storeys': '3', 'door_width': '2.412185425', 'door_height': '2.738328568', 'door_local_x': '0.000000000', 'threshold_x': '2431.552300096', 'threshold_z': '4195.687854877', 'outward_x': '-0.511142876', 'outward_z': '0.859495759'}
PROFILE=['Foyer de la couture partagée', 'Foyer de la couture partagée', 'deux habitants entretiennent textiles', 'shared_stitch', 'textile', 'effets', 'cordes', '574b41', '988776', '6d795e', 'e8e0d2', '463b33', 'bench:embroidery:sewingbox']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
