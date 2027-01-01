"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04524'
SCENE='E04524'
ROW={'origin': 'E04524', 'entrance_id': '104524', 'model': 'Cite5', 'sx': '1.205000021', 'sy': '1.047494411', 'sz': '0.922413797', 'shell_width': '20.051200350', 'shell_depth': '9.445517279', 'ground_storey_height': '3.914486616', 'upper_storey_height': '3.257707620', 'storeys': '3', 'door_width': '2.723300048', 'door_height': '2.872229676', 'door_local_x': '0.000000000', 'threshold_x': '795.630476379', 'threshold_z': '2234.544557190', 'outward_x': '0.546394335', 'outward_z': '-0.837528048'}
PROFILE=['Salle des modèles de ponts pour petits coffrets', 'Salle des modèles de ponts pour petits coffrets', 'occupants partagent carte et formes', 'salle_des_modèles_de_ponts_pour_petits_coffrets', 'carte', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:bridge:memorybox']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
