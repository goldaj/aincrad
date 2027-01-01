"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04114'
SCENE='E04114'
ROW={'origin': 'E04114', 'entrance_id': '104114', 'model': 'Cite3', 'sx': '1.362777823', 'sy': '0.960117340', 'sz': '1.121551745', 'shell_width': '22.676622967', 'shell_depth': '11.484689871', 'ground_storey_height': '3.447781368', 'upper_storey_height': '2.985964928', 'storeys': '3', 'door_width': '3.079877879', 'door_height': '2.632641747', 'door_local_x': '0.000000000', 'threshold_x': '2017.545786743', 'threshold_z': '2164.683578186', 'outward_x': '-0.533614499', 'outward_z': '-0.845727833'}
PROFILE=['Cercle des jeux de mémoire', 'Cercle des jeux de mémoire', 'occupants partagent jetons et souvenirs', 'cercle_des_jeux_de_mémoire', 'jetons', 'effets', 'souvenirs', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:gameboard:memorybox']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
