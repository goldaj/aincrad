"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e03403'
SCENE='E03403'
ROW={'origin': 'E03403', 'entrance_id': '103403', 'model': 'Cite8', 'sx': '1.215555531', 'sy': '1.051855564', 'sz': '1.045689668', 'shell_width': '20.226844039', 'shell_depth': '10.707862201', 'ground_storey_height': '4.027554955', 'upper_storey_height': '3.271270804', 'storeys': '2', 'door_width': '2.747155501', 'door_height': '2.884187957', 'door_local_x': '0.000000000', 'threshold_x': '2595.804418945', 'threshold_z': '2026.585932007', 'outward_x': '0.589196355', 'outward_z': '0.807989886'}
PROFILE=["Cercle des lecteurs d'images", 'Lecteurs d’images', 'amis qui comparent illustrations et volumes', 'images_soutiens', 'graphique', 'assises', 'manuscrit', '675043', 'bd9b74', '795c83', 'e5d8bb', '638271', 'cabinet']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
