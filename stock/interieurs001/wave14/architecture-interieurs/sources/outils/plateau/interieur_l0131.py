"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0131'
SCENE='L0131'
ROW={'origin': 'L0131', 'entrance_id': '300131', 'model': 'Logette5', 'sx': '1.378768366', 'sy': '0.963299990', 'sz': '1.245918375', 'shell_width': '12.861151320', 'shell_depth': '7.854269438', 'ground_storey_height': '3.900401658', 'upper_storey_height': '3.189486266', 'storeys': '2', 'door_width': '2.545206404', 'door_height': '2.771414070', 'door_local_x': '4.145956477', 'threshold_x': '3341.430535518', 'threshold_z': '4046.679097392', 'outward_x': '-0.282341139', 'outward_z': '-0.959314068'}
PROFILE=['Foyer du plateau d’étude enfantin', 'Foyer du plateau d’étude enfantin', 'jeunes du foyer jouent et apprennent', 'child_learning', 'jetons', 'effets', 'pions', '3e5b52', '5ea8a2', '734e51', 'b6e3dc', '736a51', 'vie']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
