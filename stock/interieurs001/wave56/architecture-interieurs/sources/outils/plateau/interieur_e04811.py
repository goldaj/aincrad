"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04811'
SCENE='E04811'
ROW={'origin': 'E04811', 'entrance_id': '104811', 'model': 'Cite0', 'sx': '0.737222248', 'sy': '1.017610669', 'sz': '0.977586188', 'shell_width': '12.267378206', 'shell_depth': '10.010482568', 'ground_storey_height': '3.896431252', 'upper_storey_height': '3.164769181', 'storeys': '2', 'door_width': '1.666122280', 'door_height': '2.790288455', 'door_local_x': '0.000000000', 'threshold_x': '1434.696186218', 'threshold_z': '2279.174443054', 'outward_x': '0.400828776', 'outward_z': '-0.916152985'}
PROFILE=['Salle des moulures de petites tables', 'Salle des moulures de petites tables', 'occupants partagent formes et graphique', 'salle_des_moulures_de_petites_tables', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:moulding:scale']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
