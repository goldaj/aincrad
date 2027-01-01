"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03401'
SCENE='E03401'
ROW={'origin': 'E03401', 'entrance_id': '103401', 'model': 'Cite7', 'sx': '1.239444464', 'sy': '1.097769499', 'sz': '1.159482768', 'shell_width': '20.624355888', 'shell_depth': '11.873103541', 'ground_storey_height': '3.942090270', 'upper_storey_height': '3.414063141', 'storeys': '3', 'door_width': '2.801144490', 'door_height': '3.010083966', 'door_local_x': '0.000000000', 'threshold_x': '3210.873555298', 'threshold_z': '2027.425532837', 'outward_x': '-0.319455513', 'outward_z': '0.947601274'}
PROFILE=['Salle des outils de jardin', 'Salle des outils de jardin', 'occupants partagent herbier et formes', 'salle_des_outils_de_jardin', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:rake:planter']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
