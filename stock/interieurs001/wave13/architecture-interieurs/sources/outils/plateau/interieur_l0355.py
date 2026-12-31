"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0355'
SCENE='L0355'
ROW={'origin': 'L0355', 'entrance_id': '300355', 'model': 'Logette2', 'sx': '1.293296679', 'sy': '0.976300001', 'sz': '1.228576027', 'shell_width': '12.063871421', 'shell_depth': '7.744943275', 'ground_storey_height': '3.953038705', 'upper_storey_height': '3.232529304', 'storeys': '3', 'door_width': '2.387425669', 'door_height': '2.808815103', 'door_local_x': '3.888943114', 'threshold_x': '2268.981748343', 'threshold_z': '3352.059634651', 'outward_x': '0.173648598', 'outward_z': '-0.984807679'}
PROFILE=['Foyer de la table des chiffres', 'Foyer de la table des chiffres', 'famille prépare les comptes domestiques', 'family_numbers', 'jetons', 'effets', 'graphique', '585337', 'b0b268', '565b85', 'e0e8bc', '755674', 'vie']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
