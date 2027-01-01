"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00611'
SCENE='E00611'
ROW={'origin': 'E00611', 'entrance_id': '100611', 'model': 'Cite11', 'sx': '1.309999951', 'sy': '1.036758542', 'sz': '0.963793104', 'shell_width': '21.798399177', 'shell_depth': '9.869241389', 'ground_storey_height': '3.722999925', 'upper_storey_height': '3.224319066', 'storeys': '3', 'door_width': '2.960599888', 'door_height': '2.842791922', 'door_local_x': '0.000000000', 'threshold_x': '3834.791133118', 'threshold_z': '1430.600344543', 'outward_x': '-0.627963075', 'outward_z': '0.778243134'}
PROFILE=['Salle des tressages d accueil', 'Salle des tressages d accueil', 'apprentis décorent tissus de porte et rideaux', 'tressages_accueil', 'textile', 'effets', 'cordes', '63503c', 'a48764', '65766c', 'e5dcc9', '504033', 'pairedplinth:weavepanel:shuttle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
