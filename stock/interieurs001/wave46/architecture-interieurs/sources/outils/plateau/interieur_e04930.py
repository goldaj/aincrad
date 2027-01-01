"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04930'
SCENE='E04930'
ROW={'origin': 'E04930', 'entrance_id': '104930', 'model': 'Cite7', 'sx': '1.151666654', 'sy': '1.153500557', 'sz': '1.155172413', 'shell_width': '19.163733117', 'shell_depth': '11.828965505', 'ground_storey_height': '4.142220500', 'upper_storey_height': '3.587386732', 'storeys': '3', 'door_width': '2.602766637', 'door_height': '3.162898527', 'door_local_x': '0.000000000', 'threshold_x': '3423.845835876', 'threshold_z': '2300.288686218', 'outward_x': '0.660394957', 'outward_z': '-0.750918438'}
PROFILE=['Maison des soigneurs de livres', 'Maison des soigneurs de livres', 'occupants partagent formes et lettres', 'maison_des_soigneurs_de_livres', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:duster:bookrest']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
