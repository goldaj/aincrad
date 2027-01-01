"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e03520'
SCENE='E03520'
ROW={'origin': 'E03520', 'entrance_id': '103520', 'model': 'Cite0', 'sx': '0.745555527', 'sy': '1.096644044', 'sz': '1.016379283', 'shell_width': '12.406043962', 'shell_depth': '10.407723862', 'ground_storey_height': '4.199050044', 'upper_storey_height': '3.410562977', 'storeys': '2', 'door_width': '1.684955490', 'door_height': '3.006997968', 'door_local_x': '0.000000000', 'threshold_x': '4753.993602905', 'threshold_z': '2043.263066101', 'outward_x': '-0.493182907', 'outward_z': '-0.869925640'}
PROFILE=['Atelier des petites teintes', 'Atelier des petites teintes', 'artistes trient pigments et motifs', 'petites_teintes', 'graphique', 'effets', 'formes', '735741', 'b18b5f', '927b64', 'ded9ca', '59422f', 'lowcase:pigmenttray:slate']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
