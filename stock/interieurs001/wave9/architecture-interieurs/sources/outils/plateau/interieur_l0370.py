"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0370'
SCENE='L0370'
ROW={'origin': 'L0370', 'entrance_id': '300370', 'model': 'Logette1', 'sx': '1.258963301', 'sy': '1.108199954', 'sz': '1.246966707', 'shell_width': '11.743609674', 'shell_depth': '7.860878120', 'ground_storey_height': '4.487101614', 'upper_storey_height': '3.669250048', 'storeys': '2', 'door_width': '2.324046254', 'door_height': '3.188291268', 'door_local_x': '-3.785702647', 'threshold_x': '2228.263331930', 'threshold_z': '3583.664024951', 'outward_x': '0.576574855', 'outward_z': '-0.817044329'}
PROFILE=['Logette : Manches à plumeau', 'Manches à plumeau', 'artisan voisin spécialisé en manches à plumeau', 'duster', 'cordes', 'réserve', 'textile', '78505f', 'bd758e', '62956b', 'e3b6c3', '546375', 'atelier']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
