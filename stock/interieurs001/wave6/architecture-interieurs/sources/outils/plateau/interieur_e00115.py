"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e00115'
SCENE='E00115'
ROW={'origin': 'E00115', 'entrance_id': '100115', 'model': 'Cite0', 'sx': '1.110000040', 'sy': '0.949691415', 'sz': '0.831034508', 'shell_width': '18.470400668', 'shell_depth': '8.509793367', 'ground_storey_height': '3.636368427', 'upper_storey_height': '2.953540300', 'storeys': '2', 'door_width': '2.508600091', 'door_height': '2.604053859', 'door_local_x': '0.000000000', 'threshold_x': '2290.343506165', 'threshold_z': '1252.422131958', 'outward_x': '0.510843039', 'outward_z': '-0.859674002'}
PROFILE=['Maison du relais des cartables', 'Relais des cartables', 'groupe de voisins qui accueille élèves et lecteurs', 'relais_cartables', 'sacs', 'bancs', 'lettres', '614b3e', 'b28f66', '486b54', 'deceaf', '6a5775', 'axes']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
