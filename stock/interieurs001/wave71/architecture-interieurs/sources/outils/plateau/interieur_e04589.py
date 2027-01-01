"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04589'
SCENE='E04589'
ROW={'origin': 'E04589', 'entrance_id': '104589', 'model': 'Cite11', 'sx': '1.225555545', 'sy': '1.060210347', 'sz': '0.927586223', 'shell_width': '20.393244261', 'shell_depth': '9.498482920', 'ground_storey_height': '3.807215357', 'upper_storey_height': '3.297254180', 'storeys': '3', 'door_width': '2.769755531', 'door_height': '2.907096772', 'door_local_x': '0.000000000', 'threshold_x': '1891.659943695', 'threshold_z': '2244.327313232', 'outward_x': '-0.317966641', 'outward_z': '-0.948101901'}
PROFILE=['Bureau des pesées de planchettes et livres', 'Bureau des pesées de planchettes et livres', 'occupants partagent formes et lettres', 'bureau_des_pesées_de_planchettes_et_livres', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:scale:bookrest']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
