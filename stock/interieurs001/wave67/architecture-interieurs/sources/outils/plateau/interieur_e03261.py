"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03261'
SCENE='E03261'
ROW={'origin': 'E03261', 'entrance_id': '103261', 'model': 'Cite1', 'sx': '0.903888917', 'sy': '1.106607676', 'sz': '1.100862101', 'shell_width': '15.040711575', 'shell_depth': '11.272827919', 'ground_storey_height': '4.135392884', 'upper_storey_height': '3.441549871', 'storeys': '3', 'door_width': '2.042788952', 'door_height': '3.034318246', 'door_local_x': '0.000000000', 'threshold_x': '4801.734662971', 'threshold_z': '1987.499993896', 'outward_x': '-0.096714363', 'outward_z': '-0.995312178'}
PROFILE=['Cercle des jeux de toupie de cour de marché', 'Cercle des jeux de toupie de cour de marché', 'occupants partagent jetons et formes', 'cercle_des_jeux_de_toupie_de_cour_de_marché', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:top:candlestand']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
