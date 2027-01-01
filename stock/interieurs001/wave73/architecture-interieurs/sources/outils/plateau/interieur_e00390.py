"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00390'
SCENE='E00390'
ROW={'origin': 'E00390', 'entrance_id': '100390', 'model': 'Cite5', 'sx': '1.188888885', 'sy': '1.044877887', 'sz': '1.031896534', 'shell_width': '19.783111054', 'shell_depth': '10.566620507', 'ground_storey_height': '3.904708663', 'upper_storey_height': '3.249570228', 'storeys': '3', 'door_width': '2.686888881', 'door_height': '2.865055166', 'door_local_x': '0.000000000', 'threshold_x': '2132.355255127', 'threshold_z': '1363.084888306', 'outward_x': '-0.587644022', 'outward_z': '0.809119586'}
PROFILE=['Maison des jeux de toupie de la salle commune', 'Maison des jeux de toupie de la salle commune', 'occupants partagent jetons et formes', 'maison_des_jeux_de_toupie_de_la_salle_commune', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:top:bridge']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
