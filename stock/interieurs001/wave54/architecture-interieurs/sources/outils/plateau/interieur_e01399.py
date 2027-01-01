"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01399'
SCENE='E01399'
ROW={'origin': 'E01399', 'entrance_id': '101399', 'model': 'Cite2', 'sx': '1.089444431', 'sy': '1.020311356', 'sz': '1.175862026', 'shell_width': '18.128355339', 'shell_depth': '12.040827146', 'ground_storey_height': '4.112875074', 'upper_storey_height': '3.173168316', 'storeys': '2', 'door_width': '2.462144415', 'door_height': '2.797693737', 'door_local_x': '0.000000000', 'threshold_x': '2968.590325317', 'threshold_z': '1636.289116821', 'outward_x': '-0.518176308', 'outward_z': '0.855273824'}
PROFILE=['Maison des copistes de chants de fête', 'Maison des copistes de chants de fête', 'occupants partagent lettres et graphique', 'maison_des_copistes_de_chants_de_fête', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:writingcase:slate']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
