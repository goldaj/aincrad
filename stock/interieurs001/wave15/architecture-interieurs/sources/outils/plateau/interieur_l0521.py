"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0521'
SCENE='L0521'
ROW={'origin': 'L0521', 'entrance_id': '300521', 'model': 'Logette1', 'sx': '1.081844453', 'sy': '0.951799989', 'sz': '1.138099822', 'shell_width': '10.091445055', 'shell_depth': '7.174581278', 'ground_storey_height': '3.853838154', 'upper_storey_height': '3.151409763', 'storeys': '2', 'door_width': '1.997084860', 'door_height': '2.738328568', 'door_local_x': '-3.253106269', 'threshold_x': '3213.756135493', 'threshold_z': '2926.935761629', 'outward_x': '0.288864317', 'outward_z': '-0.957370047'}
PROFILE=['Foyer des lettres et de la broderie', 'Foyer des lettres et de la broderie', 'couple écrit et répare au même poste', 'letters_emb', 'lettres', 'effets', 'textile', '6a5546', 'ac9674', '65766c', 'e3dac6', '554437', 'bench:quillstand:embroidery']
INDEX=18
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
