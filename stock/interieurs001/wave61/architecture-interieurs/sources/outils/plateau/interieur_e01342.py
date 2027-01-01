"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01342'
SCENE='E01342'
ROW={'origin': 'E01342', 'entrance_id': '101342', 'model': 'Cite4', 'sx': '1.255555575', 'sy': '1.090593100', 'sz': '0.943103449', 'shell_width': '20.892444771', 'shell_depth': '9.657379320', 'ground_storey_height': '4.175880978', 'upper_storey_height': '3.391744540', 'storeys': '2', 'door_width': '2.837555600', 'door_height': '2.990406279', 'door_local_x': '0.000000000', 'threshold_x': '4341.321874237', 'threshold_z': '1622.410252075', 'outward_x': '-0.351678257', 'outward_z': '0.936120934'}
PROFILE=['Atelier des bandes de tissage de tentures de lecture', 'Atelier des bandes de tissage de tentures de lecture', 'occupants partagent formes et lettres', 'atelier_des_bandes_de_tissage_de_tentures_de_lecture', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:weavepanel:bookrest']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
