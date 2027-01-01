"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01943'
SCENE='E01943'
ROW={'origin': 'E01943', 'entrance_id': '101943', 'model': 'Cite7', 'sx': '0.830555517', 'sy': '0.988608420', 'sz': '1.094827583', 'shell_width': '13.820443797', 'shell_depth': '11.211034448', 'ground_storey_height': '3.550092836', 'upper_storey_height': '3.074572186', 'storeys': '3', 'door_width': '1.877055468', 'door_height': '2.710764287', 'door_local_x': '0.000000000', 'threshold_x': '2618.194051514', 'threshold_z': '1739.563677368', 'outward_x': '-0.648651393', 'outward_z': '-0.761085653'}
PROFILE=['Cercle des archives des échanges du quartier', 'Cercle des archives des échanges du quartier', 'occupants partagent volumes et lettres', 'archives_des_échanges_du_quartier', 'volumes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:ledgeropen:scale']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
