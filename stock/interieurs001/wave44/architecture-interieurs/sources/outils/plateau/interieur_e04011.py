"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04011'
SCENE='E04011'
ROW={'origin': 'E04011', 'entrance_id': '104011', 'model': 'Cite5', 'sx': '1.205555593', 'sy': '1.017441273', 'sz': '0.882758614', 'shell_width': '20.060445065', 'shell_depth': '9.039448208', 'ground_storey_height': '3.802178036', 'upper_storey_height': '3.164242358', 'storeys': '3', 'door_width': '2.724555640', 'door_height': '2.789823970', 'door_local_x': '0.000000000', 'threshold_x': '2010.414492798', 'threshold_z': '2148.922555847', 'outward_x': '-0.510092606', 'outward_z': '-0.860119488'}
PROFILE=["Salle des plans d'approvisionnement", "Salle des plans d'approvisionnement", 'occupants partagent carte et formes', "salle_des_plans_d'approvisionnement", 'carte', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:routeboard:scale']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
