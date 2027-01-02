"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01154'
SCENE='E01154'
ROW={'origin': 'E01154', 'entrance_id': '101154', 'model': 'Cite5', 'sx': '1.386666719', 'sy': '0.980499148', 'sz': '0.910344816', 'shell_width': '23.074134205', 'shell_depth': '9.321930917', 'ground_storey_height': '3.664125317', 'upper_storey_height': '3.049352351', 'storeys': '3', 'door_width': '3.133866785', 'door_height': '2.688528665', 'door_local_x': '0.000000000', 'threshold_x': '1714.152093658', 'threshold_z': '1568.538726196', 'outward_x': '-0.462986655', 'outward_z': '-0.886365251'}
PROFILE=['Remise des époussettes et des outils de jardin', 'Remise des époussettes et des outils de jardin', 'occupants partagent effets et herbier', 'remise_des_époussettes_et_des_outils_de_jardin', 'effets', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:duster:rake']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
