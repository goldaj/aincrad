"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03388'
SCENE='E03388'
ROW={'origin': 'E03388', 'entrance_id': '103388', 'model': 'Cite9', 'sx': '0.944444438', 'sy': '1.045872927', 'sz': '1.189655225', 'shell_width': '15.715555449', 'shell_depth': '12.182069504', 'ground_storey_height': '3.908427127', 'upper_storey_height': '3.252664802', 'storeys': '3', 'door_width': '2.134444430', 'door_height': '2.867783565', 'door_local_x': '0.000000000', 'threshold_x': '4094.718202209', 'threshold_z': '2024.560083618', 'outward_x': '-0.254770729', 'outward_z': '0.967001487'}
PROFILE=["Salle des modèles de navettes d'essai", "Salle des modèles de navettes d'essai", 'occupants partagent formes et graphique', "salle_des_modèles_de_navettes_d'essai", 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:shuttle:modelarch']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
