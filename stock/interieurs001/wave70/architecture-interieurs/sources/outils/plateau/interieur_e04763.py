"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04763'
SCENE='E04763'
ROW={'origin': 'E04763', 'entrance_id': '104763', 'model': 'Cite4', 'sx': '0.791111104', 'sy': '0.967081547', 'sz': '0.907758628', 'shell_width': '13.164088763', 'shell_depth': '9.295448351', 'ground_storey_height': '3.702955243', 'upper_storey_height': '3.007623610', 'storeys': '2', 'door_width': '1.787911094', 'door_height': '2.651737601', 'door_local_x': '0.000000000', 'threshold_x': '1518.540864868', 'threshold_z': '2272.946984863', 'outward_x': '0.383167123', 'outward_z': '-0.923679033'}
PROFILE=['Maison des pots de jardin à étiquettes de lecture', 'Maison des pots de jardin à étiquettes de lecture', 'occupants partagent herbier et lettres', 'maison_des_pots_de_jardin_à_étiquettes_de_lecture', 'herbier', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:planter:writingcase']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
