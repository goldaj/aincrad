"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02654'
SCENE='E02654'
ROW={'origin': 'E02654', 'entrance_id': '102654', 'model': 'Cite2', 'sx': '1.248888888', 'sy': '0.983650506', 'sz': '0.906896547', 'shell_width': '20.781511090', 'shell_depth': '9.286620642', 'ground_storey_height': '3.965095188', 'upper_storey_height': '3.059153072', 'storeys': '2', 'door_width': '2.822488886', 'door_height': '2.697169686', 'door_local_x': '0.000000000', 'threshold_x': '2525.182371521', 'threshold_z': '1873.732385559', 'outward_x': '-0.647721072', 'outward_z': '-0.761877558'}
PROFILE=['Atelier des préparations de couture', 'Atelier des préparations de couture', 'occupants partagent textile et formes', 'atelier_des_préparations_de_couture', 'textile', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:sewingbox:shuttle']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
