"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e04636'
SCENE='E04636'
ROW={'origin': 'E04636', 'entrance_id': '104636', 'model': 'Rue1', 'sx': '1.288888854', 'sy': '1.115349054', 'sz': '0.905172396', 'shell_width': '21.447110527', 'shell_depth': '9.268965339', 'ground_storey_height': '4.170290114', 'upper_storey_height': '3.468735559', 'storeys': '3', 'door_width': '2.394755490', 'door_height': '2.976866626', 'door_local_x': '0.000000000', 'threshold_x': '3898.428547745', 'threshold_z': '2260.330758667', 'outward_x': '-0.263536338', 'outward_z': '0.964649469'}
PROFILE=['Boulangerie des petits biscuits ronds', 'Biscuits ronds', 'boulanger des petits biscuits comme encas', 'biscuits_ilot', 'pain', 'comptoir', 'boites', '79583d', 'c6a575', '976b52', 'efdaba', '67594a', 'galerie']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
