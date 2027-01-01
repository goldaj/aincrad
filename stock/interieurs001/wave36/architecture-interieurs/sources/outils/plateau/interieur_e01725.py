"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01725'
SCENE='E01725'
ROW={'origin': 'E01725', 'entrance_id': '101725', 'model': 'Cite2', 'sx': '0.866111122', 'sy': '0.979526401', 'sz': '1.026724120', 'shell_width': '14.412089067', 'shell_depth': '10.513654984', 'ground_storey_height': '3.948470921', 'upper_storey_height': '3.046327106', 'storeys': '2', 'door_width': '1.957411135', 'door_height': '2.685861390', 'door_local_x': '0.000000000', 'threshold_x': '1772.905836792', 'threshold_z': '1692.411253357', 'outward_x': '-0.466849742', 'outward_z': '-0.884336654'}
PROFILE=['Salle des pots décorés', 'Salle des pots décorés', 'occupants partagent graphique et formes', 'salle_des_pots_décorés', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bottle:tilemodel']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
