"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03202'
SCENE='E03202'
ROW={'origin': 'E03202', 'entrance_id': '103202', 'model': 'Cite2', 'sx': '1.215555600', 'sy': '1.012555957', 'sz': '1.068965497', 'shell_width': '20.226845181', 'shell_depth': '10.946206687', 'ground_storey_height': '4.081613062', 'upper_storey_height': '3.149049026', 'storeys': '2', 'door_width': '2.747155656', 'door_height': '2.776428434', 'door_local_x': '0.000000000', 'threshold_x': '2226.168388214', 'threshold_z': '1976.478161621', 'outward_x': '0.248182707', 'outward_z': '-0.968713241'}
PROFILE=['Salle des essais de bougeoirs', 'Salle des essais de bougeoirs', 'occupants partagent formes et graphique', 'salle_des_essais_de_bougeoirs', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:tilemodel']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
