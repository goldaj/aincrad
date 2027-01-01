"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e03591'
SCENE='E03591'
ROW={'origin': 'E03591', 'entrance_id': '103591', 'model': 'Cite6', 'sx': '1.109444445', 'sy': '0.999681592', 'sz': '1.252586200', 'shell_width': '18.461155560', 'shell_depth': '12.826482684', 'ground_storey_height': '4.029716497', 'upper_storey_height': '3.109009751', 'storeys': '2', 'door_width': '2.507344445', 'door_height': '2.741126925', 'door_local_x': '0.000000000', 'threshold_x': '948.181351929', 'threshold_z': '2068.907241211', 'outward_x': '0.577145191', 'outward_z': '0.816641555'}
PROFILE=['Salle de comptabilité des associations', 'Salle de comptabilité des associations', 'habitants apprennent registres de prêt et mesure', 'comptabilite_associations', 'lettres', 'effets', 'volumes', '594739', '9b826b', '65766c', 'e3dac6', '44372c', 'steppedbench:bookrest:measure']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
