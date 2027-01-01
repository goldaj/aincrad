"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e04921'
SCENE='E04921'
ROW={'origin': 'E04921', 'entrance_id': '104921', 'model': 'Cite5', 'sx': '0.769444420', 'sy': '1.098992229', 'sz': '0.888793141', 'shell_width': '12.803555153', 'shell_depth': '9.101241764', 'ground_storey_height': '4.106933958', 'upper_storey_height': '3.417865831', 'storeys': '3', 'door_width': '1.738944390', 'door_height': '3.013436691', 'door_local_x': '0.000000000', 'threshold_x': '3312.760635986', 'threshold_z': '2299.819906616', 'outward_x': '0.679185154', 'outward_z': '-0.733966980'}
PROFILE=['Atelier des petits modèles de fenêtre', 'Atelier des petits modèles de fenêtre', 'bâtisseurs partagent cadres et motifs de façade', 'modeles_fenetre', 'maquette', 'effets', 'plans', '735741', 'b18b5f', '927b64', 'ded9ca', '59422f', 'framed:moulding:measure']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
