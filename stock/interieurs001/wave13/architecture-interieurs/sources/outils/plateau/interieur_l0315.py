"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0315'
SCENE='L0315'
ROW={'origin': 'L0315', 'entrance_id': '300315', 'model': 'Logette4', 'sx': '1.244794346', 'sy': '1.062999964', 'sz': '1.294943817', 'shell_width': '11.611441660', 'shell_depth': '8.163325819', 'ground_storey_height': '4.304086853', 'upper_storey_height': '3.519592880', 'storeys': '3', 'door_width': '2.297890363', 'door_height': '3.058250896', 'door_local_x': '0.000000000', 'threshold_x': '2573.519584476', 'threshold_z': '4401.725998341', 'outward_x': '-0.527845579', 'outward_z': '0.849340358'}
PROFILE=['Foyer de l’apprentie brodeuse', 'Foyer de l’apprentie brodeuse', 'résidence d’une apprentie en textile', 'apprentice_emb', 'textile', 'effets', 'cordes', '61473d', 'a37e5f', '47626e', 'e8d6bc', '645675', 'vie']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
