"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02170'
SCENE='E02170'
ROW={'origin': 'E02170', 'entrance_id': '102170', 'model': 'Cite11', 'sx': '1.115000006', 'sy': '1.080896854', 'sz': '0.920689678', 'shell_width': '18.553600101', 'shell_depth': '9.427862303', 'ground_storey_height': '3.881500604', 'upper_storey_height': '3.361589217', 'storeys': '3', 'door_width': '2.519900014', 'door_height': '2.963819175', 'door_local_x': '0.000000000', 'threshold_x': '2210.345814209', 'threshold_z': '1790.022491760', 'outward_x': '-0.560928029', 'outward_z': '0.827864570'}
PROFILE=['Cercle des cordons de métier', 'Cercle des cordons de métier', 'occupants partagent textile et formes', 'cercle_des_cordons_de_métier', 'textile', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:braidframe:comb']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
