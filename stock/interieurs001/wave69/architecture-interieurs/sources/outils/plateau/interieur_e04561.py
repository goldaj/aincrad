"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04561'
SCENE='E04561'
ROW={'origin': 'E04561', 'entrance_id': '104561', 'model': 'Cite0', 'sx': '0.947777775', 'sy': '1.014403224', 'sz': '0.848275830', 'shell_width': '15.771022179', 'shell_depth': '8.686344499', 'ground_storey_height': '3.884149945', 'upper_storey_height': '3.154794027', 'storeys': '2', 'door_width': '2.141977772', 'door_height': '2.781493640', 'door_local_x': '0.000000000', 'threshold_x': '648.921843872', 'threshold_z': '2248.042535095', 'outward_x': '-0.609730257', 'outward_z': '0.792608991'}
PROFILE=['Salle des parties de toupies sur damier', 'Salle des parties de toupies sur damier', 'occupants partagent jetons et graphique', 'salle_des_parties_de_toupies_sur_damier', 'jetons', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:top:slate']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
