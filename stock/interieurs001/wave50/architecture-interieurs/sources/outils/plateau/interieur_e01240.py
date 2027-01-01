"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01240'
SCENE='E01240'
ROW={'origin': 'E01240', 'entrance_id': '101240', 'model': 'Cite11', 'sx': '1.165000010', 'sy': '1.073461294', 'sz': '1.157758611', 'shell_width': '19.385600174', 'shell_depth': '11.855448181', 'ground_storey_height': '3.854799507', 'upper_storey_height': '3.338464625', 'storeys': '3', 'door_width': '2.632900024', 'door_height': '2.943430869', 'door_local_x': '0.000000000', 'threshold_x': '3515.872499084', 'threshold_z': '1599.891717529', 'outward_x': '-0.525917051', 'outward_z': '0.850535864'}
PROFILE=['Maison des rédacteurs en voyage', 'Maison des rédacteurs en voyage', 'occupants partagent lettres et formes', 'maison_des_rédacteurs_en_voyage', 'lettres', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:writingcase:bridge']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
