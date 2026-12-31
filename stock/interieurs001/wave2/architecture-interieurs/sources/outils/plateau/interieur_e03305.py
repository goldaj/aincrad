"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e03305'
SCENE='E03305'
ROW={'origin': 'E03305', 'entrance_id': '103305', 'model': 'Cite10', 'sx': '1.386111143', 'sy': '1.023986220', 'sz': '1.068103505', 'shell_width': '23.064889416', 'shell_depth': '10.937379892', 'ground_storey_height': '4.127688454', 'upper_storey_height': '3.184597145', 'storeys': '2', 'door_width': '3.132611183', 'door_height': '2.807770216', 'door_local_x': '0.000000000', 'threshold_x': '3403.653172302', 'threshold_z': '1995.242407227', 'outward_x': '-0.200564986', 'outward_z': '-0.979680400'}
PROFILE=["Cercle des collectionneurs d'empreintes", 'Collection d’empreintes', 'voisins qui comparent formes abstraites', 'empreintes_table', 'formes', 'rangement', 'boites', '4c4240', 'ac8768', '526b81', 'd9cdb5', '91664d', 'atelier']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
