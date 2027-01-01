"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01212'
SCENE='E01212'
ROW={'origin': 'E01212', 'entrance_id': '101212', 'model': 'Cite4', 'sx': '1.382222268', 'sy': '1.087071657', 'sz': '1.110344847', 'shell_width': '23.000178534', 'shell_depth': '11.369931231', 'ground_storey_height': '4.162397375', 'upper_storey_height': '3.380792854', 'storeys': '2', 'door_width': '3.123822325', 'door_height': '2.980750484', 'door_local_x': '0.000000000', 'threshold_x': '2440.308157539', 'threshold_z': '1581.223841553', 'outward_x': '-0.081242702', 'outward_z': '-0.996694348'}
PROFILE=['Cercle des plans de jardins clos', 'Cercle des plans de jardins clos', 'occupants partagent carte et herbier', 'cercle_des_plans_de_jardins_clos', 'carte', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:routeboard:herbariumopen']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
