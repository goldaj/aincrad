"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01956'
SCENE='E01956'
ROW={'origin': 'E01956', 'entrance_id': '101956', 'model': 'Cite10', 'sx': '0.945555552', 'sy': '1.015743613', 'sz': '0.900000010', 'shell_width': '15.734044378', 'shell_depth': '9.216000103', 'ground_storey_height': '4.094462505', 'upper_storey_height': '3.158962637', 'storeys': '2', 'door_width': '2.136955547', 'door_height': '2.785168988', 'door_local_x': '0.000000000', 'threshold_x': '1766.275906372', 'threshold_z': '1742.391716003', 'outward_x': '-0.469625646', 'outward_z': '-0.882865648'}
PROFILE=['Foyer des préparateurs de collations', 'Foyer des préparateurs de collations', 'occupants partagent formes et lettres', 'foyer_des_préparateurs_de_collations', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:breadboard:scale']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
