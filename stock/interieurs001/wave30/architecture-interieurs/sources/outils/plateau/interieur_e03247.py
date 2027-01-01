"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03247'
SCENE='E03247'
ROW={'origin': 'E03247', 'entrance_id': '103247', 'model': 'Cite5', 'sx': '0.819444469', 'sy': '1.092634439', 'sz': '0.887068945', 'shell_width': '13.635555957', 'shell_depth': '9.083585999', 'ground_storey_height': '4.083174900', 'upper_storey_height': '3.398093107', 'storeys': '3', 'door_width': '1.851944499', 'door_height': '2.996003633', 'door_local_x': '0.000000000', 'threshold_x': '1295.157965508', 'threshold_z': '1985.244825439', 'outward_x': '0.085416917', 'outward_z': '-0.996345297'}
PROFILE=['Atelier des modèles de seuils', 'Atelier des modèles de seuils', 'occupants partagent maquette et graphique', 'atelier_des_modèles_de_seuils', 'maquette', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:modelarch:tilemodel']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
