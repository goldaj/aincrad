"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03011'
SCENE='E03011'
ROW={'origin': 'E03011', 'entrance_id': '103011', 'model': 'Cite7', 'sx': '1.008333354', 'sy': '1.001375079', 'sz': '0.995689624', 'shell_width': '16.778667002', 'shell_depth': '10.195861745', 'ground_storey_height': '3.595937909', 'upper_storey_height': '3.114276496', 'storeys': '3', 'door_width': '2.278833379', 'door_height': '2.745770467', 'door_local_x': '0.000000000', 'threshold_x': '1895.470303040', 'threshold_z': '1946.250285645', 'outward_x': '-0.653156334', 'outward_z': '0.757223087'}
PROFILE=['Maison des navettes et outils de nettoyage du linge', 'Maison des navettes et outils de nettoyage du linge', 'occupants partagent formes et effets', 'maison_des_navettes_et_outils_de_nettoyage_du_linge', 'formes', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:shuttle:duster']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
