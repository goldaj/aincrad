"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04501'
SCENE='E04501'
ROW={'origin': 'E04501', 'entrance_id': '104501', 'model': 'Cite6', 'sx': '1.021111105', 'sy': '1.024913073', 'sz': '1.247413815', 'shell_width': '16.991288793', 'shell_depth': '12.773517463', 'ground_storey_height': '4.131424596', 'upper_storey_height': '3.187479656', 'storeys': '2', 'door_width': '2.307711098', 'door_height': '2.810311645', 'door_local_x': '0.000000000', 'threshold_x': '4819.678568726', 'threshold_z': '2230.015167847', 'outward_x': '-0.504376946', 'outward_z': '-0.863483582'}
PROFILE=['Salle des relevés des tournées', 'Salle des relevés des tournées', 'occupants partagent carte et lettres', 'salle_des_relevés_des_tournées', 'carte', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:routeboard:ledgeropen']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
