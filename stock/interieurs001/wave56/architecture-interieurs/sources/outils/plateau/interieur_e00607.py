"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00607'
SCENE='E00607'
ROW={'origin': 'E00607', 'entrance_id': '100607', 'model': 'Cite1', 'sx': '1.215000045', 'sy': '1.123315692', 'sz': '1.206034466', 'shell_width': '20.217600744', 'shell_depth': '12.349792930', 'ground_storey_height': '4.197830741', 'upper_storey_height': '3.493511802', 'storeys': '3', 'door_width': '2.745900101', 'door_height': '3.080131627', 'door_local_x': '0.000000000', 'threshold_x': '3486.541058350', 'threshold_z': '1420.393125610', 'outward_x': '0.547563225', 'outward_z': '-0.836764313'}
PROFILE=['Cercle des lecteurs de traités de tissage', 'Cercle des lecteurs de traités de tissage', 'occupants partagent lettres et formes', 'cercle_des_lecteurs_de_traités_de_tissage', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bookrest:shuttle']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
