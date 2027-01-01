"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04422'
SCENE='E04422'
ROW={'origin': 'E04422', 'entrance_id': '104422', 'model': 'Cite10', 'sx': '1.322777756', 'sy': '0.954332530', 'sz': '0.902586220', 'shell_width': '22.011021862', 'shell_depth': '9.242482896', 'ground_storey_height': '3.846914430', 'upper_storey_height': '2.967974170', 'storeys': '2', 'door_width': '2.989477729', 'door_height': '2.616779799', 'door_local_x': '0.000000000', 'threshold_x': '3886.157272110', 'threshold_z': '2226.407247009', 'outward_x': '-0.255951957', 'outward_z': '0.966689503'}
PROFILE=['Salle des outils de jardinage', 'Salle des outils de jardinage', 'occupants partagent herbier et formes', 'salle_des_outils_de_jardinage', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:rake:seedbox']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
