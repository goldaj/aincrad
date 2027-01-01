"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01018'
SCENE='E01018'
ROW={'origin': 'E01018', 'entrance_id': '101018', 'model': 'Cite7', 'sx': '1.431111145', 'sy': '1.136225343', 'sz': '1.251724138', 'shell_width': '23.813689457', 'shell_depth': '12.817655175', 'ground_storey_height': '4.080185206', 'upper_storey_height': '3.533660816', 'storeys': '3', 'door_width': '3.234311188', 'door_height': '3.115529890', 'door_local_x': '0.000000000', 'threshold_x': '1622.640560608', 'threshold_z': '1543.294965820', 'outward_x': '0.589901213', 'outward_z': '0.807475423'}
PROFILE=['Atelier des teintes d ornements domestiques', 'Atelier des teintes d ornements domestiques', 'artistes préparent motifs et petits carreaux', 'teintes_ornements_domestiques', 'graphique', 'effets', 'formes', '6a5546', 'ac9674', '6d795e', 'ded9ca', '554437', 'pairedplinth:tilemodel:pigmenttray']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
