"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02031'
SCENE='E02031'
ROW={'origin': 'E02031', 'entrance_id': '102031', 'model': 'Cite0', 'sx': '0.694999974', 'sy': '0.989231884', 'sz': '1.003448274', 'shell_width': '11.564799572', 'shell_depth': '10.275310322', 'ground_storey_height': '3.787768886', 'upper_storey_height': '3.076511161', 'storeys': '2', 'door_width': '1.570699942', 'door_height': '2.712473827', 'door_local_x': '0.000000000', 'threshold_x': '3866.023227997', 'threshold_z': '1756.523219604', 'outward_x': '0.391855443', 'outward_z': '-0.920026799'}
PROFILE=['Maison des conservateurs de fioles de salle de danse de printemps', 'Maison des conservateurs de fioles de salle de danse de printemps', 'occupants partagent formes et herbier', 'maison_des_conservateurs_de_fioles_de_salle_de_danse_de_printemps', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:bottle:planter']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
