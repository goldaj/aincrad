"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0217'
SCENE='L0217'
ROW={'origin': 'L0217', 'entrance_id': '300217', 'model': 'Logette4', 'sx': '1.347398882', 'sy': '1.062399983', 'sz': '1.241947852', 'shell_width': '12.568536775', 'shell_depth': '7.829239262', 'ground_storey_height': '4.301657533', 'upper_storey_height': '3.517606345', 'storeys': '3', 'door_width': '2.487298337', 'door_height': '3.056524752', 'door_local_x': '0.000000000', 'threshold_x': '3394.121484582', 'threshold_z': '4547.811318798', 'outward_x': '-0.214565221', 'outward_z': '-0.976709663'}
PROFILE=['Foyer des nappes et ravaudages', 'Foyer des nappes et ravaudages', 'habitant prépare morceaux textiles et fils', 'nappes_ravaudages', 'textile', 'effets', 'cordes', '63503c', 'a48764', '6f728a', 'ded9ca', '504033', 'bench:shuttle:sewingbox']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
