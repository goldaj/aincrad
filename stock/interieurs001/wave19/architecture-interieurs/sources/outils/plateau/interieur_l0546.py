"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0546'
SCENE='L0546'
ROW={'origin': 'L0546', 'entrance_id': '300546', 'model': 'Logette1', 'sx': '1.033275124', 'sy': '0.981100023', 'sz': '1.167921420', 'shell_width': '9.638390358', 'shell_depth': '7.362576632', 'ground_storey_height': '3.972473992', 'upper_storey_height': '3.248422175', 'storeys': '2', 'door_width': '1.907425879', 'door_height': '2.822624766', 'door_local_x': '-3.107058298', 'threshold_x': '3291.923692207', 'threshold_z': '2486.225521048', 'outward_x': '0.617722557', 'outward_z': '-0.786396110'}
PROFILE=['Logette du tri des semences', 'Logette du tri des semences', 'voisins partagent petites semences de jardin', 'tri_semences', 'herbier', 'effets', 'pots', '594739', '9b826b', '87697e', 'e8e0d2', '44372c', 'desk:seedbox:gardenlabel']
INDEX=13
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
