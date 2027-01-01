"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04487'
SCENE='E04487'
ROW={'origin': 'E04487', 'entrance_id': '104487', 'model': 'Cite9', 'sx': '1.117222197', 'sy': '0.945821404', 'sz': '1.215517270', 'shell_width': '18.590577362', 'shell_depth': '12.446896841', 'ground_storey_height': '3.534534588', 'upper_storey_height': '2.941504568', 'storeys': '3', 'door_width': '2.524922166', 'door_height': '2.593442291', 'door_local_x': '0.000000000', 'threshold_x': '4552.897821655', 'threshold_z': '2227.428293457', 'outward_x': '-0.455078717', 'outward_z': '-0.890451212'}
PROFILE=['Atelier des cadres de souvenirs', 'Atelier des cadres de souvenirs', 'occupants partagent formes et graphique', 'atelier_des_cadres_de_souvenirs', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:memorybox:tilemodel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
