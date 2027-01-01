"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04709'
SCENE='E04709'
ROW={'origin': 'E04709', 'entrance_id': '104709', 'model': 'Cite5', 'sx': '0.993333357', 'sy': '1.104573846', 'sz': '1.144827534', 'shell_width': '16.529067063', 'shell_depth': '11.723033951', 'ground_storey_height': '4.127792462', 'upper_storey_height': '3.435224661', 'storeys': '3', 'door_width': '2.244933387', 'door_height': '3.028741485', 'door_local_x': '0.000000000', 'threshold_x': '1901.751393433', 'threshold_z': '2262.411260986', 'outward_x': '-0.306858325', 'outward_z': '-0.951755204'}
PROFILE=['Salle des modèles de poutres fines', 'Salle des modèles de poutres fines', 'occupants partagent maquette et formes', 'modèles_de_poutres_fines', 'maquette', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:bridge:measure']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
