"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02132'
SCENE='E02132'
ROW={'origin': 'E02132', 'entrance_id': '102132', 'model': 'Cite0', 'sx': '1.287777783', 'sy': '1.096535087', 'sz': '0.899137905', 'shell_width': '21.428622306', 'shell_depth': '9.207172152', 'ground_storey_height': '4.198632847', 'upper_storey_height': '3.410224119', 'storeys': '2', 'door_width': '2.910377789', 'door_height': '3.006699208', 'door_local_x': '0.000000000', 'threshold_x': '2314.539429169', 'threshold_z': '1775.047028198', 'outward_x': '0.547271121', 'outward_z': '-0.836955387'}
PROFILE=['Cabinet des flacons pour encre sur ardoise', 'Cabinet des flacons pour encre sur ardoise', 'occupants partagent graphique et lettres', 'cabinet_des_flacons_pour_encre_sur_ardoise', 'graphique', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bottle:slate']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
