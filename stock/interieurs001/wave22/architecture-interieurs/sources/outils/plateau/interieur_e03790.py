"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e03790'
SCENE='E03790'
ROW={'origin': 'E03790', 'entrance_id': '103790', 'model': 'Cite10', 'sx': '0.982222205', 'sy': '1.034148455', 'sz': '1.234482752', 'shell_width': '16.344177491', 'shell_depth': '12.641103385', 'ground_storey_height': '4.168652421', 'upper_storey_height': '3.216201694', 'storeys': '2', 'door_width': '2.219822183', 'door_height': '2.835635063', 'door_local_x': '0.000000000', 'threshold_x': '1933.811402893', 'threshold_z': '2104.150258789', 'outward_x': '-0.517130999', 'outward_z': '-0.855906262'}
PROFILE=['Salle des jouets de plateau', 'Salle des jouets de plateau', 'enfants jouent aux règles simples sans pari', 'jouets_plateau', 'jetons', 'effets', 'pions', '594739', '9b826b', '8b6656', 'e3dac6', '44372c', 'framed:gameboard:beadtray']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
