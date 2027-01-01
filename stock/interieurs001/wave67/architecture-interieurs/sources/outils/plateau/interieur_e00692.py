"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00692'
SCENE='E00692'
ROW={'origin': 'E00692', 'entrance_id': '100692', 'model': 'Cite8', 'sx': '1.035555535', 'sy': '1.069322228', 'sz': '0.999999986', 'shell_width': '17.231644098', 'shell_depth': '10.239999853', 'ground_storey_height': '4.094434813', 'upper_storey_height': '3.325592130', 'storeys': '2', 'door_width': '2.340355509', 'door_height': '2.932081550', 'door_local_x': '0.000000000', 'threshold_x': '2948.506491394', 'threshold_z': '1456.020138855', 'outward_x': '0.577430228', 'outward_z': '0.816440036'}
PROFILE=['Remise des outils de jardinage en prêt de quartier', 'Remise des outils de jardinage en prêt de quartier', 'occupants partagent herbier et formes', 'remise_des_outils_de_jardinage_en_prêt_de_quartier', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:rake:scale']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
