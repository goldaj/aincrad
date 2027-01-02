"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03341'
SCENE='E03341'
ROW={'origin': 'E03341', 'entrance_id': '103341', 'model': 'Cite3', 'sx': '0.864999993', 'sy': '1.033931136', 'sz': '1.264655121', 'shell_width': '14.393599882', 'shell_depth': '12.950068437', 'ground_storey_height': '3.712846710', 'upper_storey_height': '3.215525833', 'storeys': '3', 'door_width': '1.954899984', 'door_height': '2.835039175', 'door_local_x': '0.000000000', 'threshold_x': '3915.720240326', 'threshold_z': '2015.608113403', 'outward_x': '-0.304199336', 'outward_z': '0.952608400'}
PROFILE=["Foyer des toupies près des registres du jeu d'étage", "Foyer des toupies près des registres du jeu d'étage", 'occupants partagent jetons et lettres', "foyer_des_toupies_près_des_registres_du_jeu_d'étage", 'jetons', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:top:ledgeropen']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
