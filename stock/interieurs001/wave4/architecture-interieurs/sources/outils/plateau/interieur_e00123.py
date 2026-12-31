"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e00123'
SCENE='E00123'
ROW={'origin': 'E00123', 'entrance_id': '100123', 'model': 'Cite9', 'sx': '1.163333321', 'sy': '1.029309630', 'sz': '0.881034466', 'shell_width': '19.357866465', 'shell_depth': '9.021792931', 'ground_storey_height': '3.846530089', 'upper_storey_height': '3.201152951', 'storeys': '3', 'door_width': '2.629133306', 'door_height': '2.822367007', 'door_local_x': '0.000000000', 'threshold_x': '3522.718863220', 'threshold_z': '1255.609508667', 'outward_x': '0.358856719', 'outward_z': '-0.933392659'}
PROFILE=['Maison du club de navigation imaginaire', 'Navigation imaginaire', "amis qui dessinent des itinéraires d'eau fictifs", 'navires_reliefs', 'maquette', 'bancs', 'carte', '644f3d', 'ae9576', '557983', 'e2d9be', '896653', 'atelier']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
