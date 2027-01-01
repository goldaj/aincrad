"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04498'
SCENE='E04498'
ROW={'origin': 'E04498', 'entrance_id': '104498', 'model': 'Cite7', 'sx': '0.901111114', 'sy': '1.100307465', 'sz': '0.939655148', 'shell_width': '14.994488935', 'shell_depth': '9.622068715', 'ground_storey_height': '3.951204105', 'upper_storey_height': '3.421956215', 'storeys': '3', 'door_width': '2.036511117', 'door_height': '3.017043068', 'door_local_x': '0.000000000', 'threshold_x': '4432.845428314', 'threshold_z': '2230.171251831', 'outward_x': '0.354454251', 'outward_z': '-0.935073358'}
PROFILE=["Maison des tisserands de l'heure", "Maison des tisserands de l'heure", 'occupants partagent formes et lettres', "maison_des_tisserands_de_l'heure", 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:bell']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
