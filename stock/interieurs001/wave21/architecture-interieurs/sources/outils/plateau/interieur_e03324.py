"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03324'
SCENE='E03324'
ROW={'origin': 'E03324', 'entrance_id': '103324', 'model': 'Cite0', 'sx': '1.288333359', 'sy': '1.056677818', 'sz': '0.997413815', 'shell_width': '21.437867098', 'shell_depth': '10.213517468', 'ground_storey_height': '4.046019366', 'upper_storey_height': '3.286268015', 'storeys': '2', 'door_width': '2.911633392', 'door_height': '2.897410578', 'door_local_x': '0.000000000', 'threshold_x': '2511.328043518', 'threshold_z': '2000.674124756', 'outward_x': '-0.615248770', 'outward_z': '-0.788333021'}
PROFILE=['Atelier des jeux de bois décorés', 'Atelier des jeux de bois décorés', 'artistes peignent jetons de loisir', 'jeux_bois_decores', 'jetons', 'effets', 'pions', '594739', '9b826b', '9a7567', 'ded9ca', '44372c', 'pairedplinth:gameboard:top']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
