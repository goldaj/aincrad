"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01221'
SCENE='E01221'
ROW={'origin': 'E01221', 'entrance_id': '101221', 'model': 'Cite6', 'sx': '1.064444468', 'sy': '0.962388813', 'sz': '1.203448277', 'shell_width': '17.712355944', 'shell_depth': '12.323310353', 'ground_storey_height': '3.879389307', 'upper_storey_height': '2.993029210', 'storeys': '2', 'door_width': '2.405644497', 'door_height': '2.638870127', 'door_local_x': '0.000000000', 'threshold_x': '4009.740761719', 'threshold_z': '1596.033504639', 'outward_x': '-0.433187218', 'outward_z': '0.901303963'}
PROFILE=['Cercle des jeux de toupies peintes', 'Cercle des jeux de toupies peintes', 'occupants partagent jetons et graphique', 'cercle_des_jeux_de_toupies_peintes', 'jetons', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:top:tilemodel']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
