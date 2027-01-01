"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01950'
SCENE='E01950'
ROW={'origin': 'E01950', 'entrance_id': '101950', 'model': 'Cite8', 'sx': '0.971666696', 'sy': '1.090089798', 'sz': '1.237931016', 'shell_width': '16.168533814', 'shell_depth': '12.676413600', 'ground_storey_height': '4.173953836', 'upper_storey_height': '3.390179272', 'storeys': '2', 'door_width': '2.195966732', 'door_height': '2.989026226', 'door_local_x': '0.000000000', 'threshold_x': '4374.872617645', 'threshold_z': '1750.975180054', 'outward_x': '-0.315152158', 'outward_z': '0.949041157'}
PROFILE=['Salle des essais de clochettes', 'Salle des essais de clochettes', 'occupants partagent formes et graphique', 'salle_des_essais_de_clochettes', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bell:tilemodel']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
