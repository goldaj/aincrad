"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04813'
SCENE='E04813'
ROW={'origin': 'E04813', 'entrance_id': '104813', 'model': 'Cite11', 'sx': '0.804999985', 'sy': '1.070543051', 'sz': '1.170689663', 'shell_width': '13.395199743', 'shell_depth': '11.987862145', 'ground_storey_height': '3.844320095', 'upper_storey_height': '3.329388888', 'storeys': '3', 'door_width': '1.819299965', 'door_height': '2.935429045', 'door_local_x': '0.000000000', 'threshold_x': '1536.353627930', 'threshold_z': '2278.472429199', 'outward_x': '0.424357461', 'outward_z': '-0.905494752'}
PROFILE=['Salle des comptes de parcours', 'Salle des comptes de parcours', 'occupants partagent carte et lettres', 'salle_des_comptes_de_parcours', 'carte', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:routeboard:ledgeropen']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
