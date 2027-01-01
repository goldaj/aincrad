"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04886'
SCENE='E04886'
ROW={'origin': 'E04886', 'entrance_id': '104886', 'model': 'Cite5', 'sx': '0.736666678', 'sy': '1.123803496', 'sz': '1.087068911', 'shell_width': '12.258133528', 'shell_depth': '11.131585646', 'ground_storey_height': '4.199653666', 'upper_storey_height': '3.495028874', 'storeys': '3', 'door_width': '1.664866693', 'door_height': '3.081469187', 'door_local_x': '0.000000000', 'threshold_x': '2975.222283173', 'threshold_z': '2302.487720947', 'outward_x': '-0.243953541', 'outward_z': '0.969786920'}
PROFILE=['Atelier des toiles de mesure', 'Atelier des toiles de mesure', 'occupants partagent formes et lettres', 'atelier_des_toiles_de_mesure', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:weavepanel:ledgeropen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
