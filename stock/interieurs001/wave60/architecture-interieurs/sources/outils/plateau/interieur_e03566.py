"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03566'
SCENE='E03566'
ROW={'origin': 'E03566', 'entrance_id': '103566', 'model': 'Cite0', 'sx': '0.751666684', 'sy': '1.027494550', 'sz': '0.854310324', 'shell_width': '12.507733627', 'shell_depth': '8.748137721', 'ground_storey_height': '3.934276631', 'upper_storey_height': '3.195508050', 'storeys': '2', 'door_width': '1.698766707', 'door_height': '2.817390055', 'door_local_x': '0.000000000', 'threshold_x': '824.888967285', 'threshold_z': '2061.543407593', 'outward_x': '0.598744053', 'outward_z': '0.800940422'}
PROFILE=['Atelier des navettes à motif de bourgeons', 'Atelier des navettes à motif de bourgeons', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_de_bourgeons', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:shuttle:herbariumopen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
