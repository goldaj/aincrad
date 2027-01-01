"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e04928'
SCENE='E04928'
ROW={'origin': 'E04928', 'entrance_id': '104928', 'model': 'Cite2', 'sx': '0.930555542', 'sy': '1.040186882', 'sz': '1.103448287', 'shell_width': '15.484444212', 'shell_depth': '11.299310462', 'ground_storey_height': '4.192993321', 'upper_storey_height': '3.234981203', 'storeys': '2', 'door_width': '2.103055524', 'door_height': '2.852192430', 'door_local_x': '0.000000000', 'threshold_x': '2794.112181396', 'threshold_z': '2300.340136108', 'outward_x': '-0.652759754', 'outward_z': '-0.757564983'}
PROFILE=['Atelier des petits motifs géométriques', 'Atelier des petits motifs géométriques', 'apprentis assemblent motifs décoratifs de bois', 'motifs_geometriques', 'maquette', 'effets', 'formes', '63503c', 'a48764', '8b6656', 'ded9ca', '504033', 'framed:moulding:braidframe']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
