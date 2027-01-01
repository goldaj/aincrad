"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04166'
SCENE='E04166'
ROW={'origin': 'E04166', 'entrance_id': '104166', 'model': 'Cite0', 'sx': '0.894999989', 'sy': '1.014444709', 'sz': '0.993103455', 'shell_width': '14.892799811', 'shell_depth': '10.169379376', 'ground_storey_height': '3.884308790', 'upper_storey_height': '3.154923044', 'storeys': '2', 'door_width': '2.022699974', 'door_height': '2.781607392', 'door_local_x': '0.000000000', 'threshold_x': '4335.627866974', 'threshold_z': '2183.605740051', 'outward_x': '-0.320943611', 'outward_z': '0.947098304'}
PROFILE=['Cercle des notes de couleurs', 'Cercle des notes de couleurs', 'occupants partagent volumes et graphique', 'cercle_des_notes_de_couleurs', 'volumes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:ledgeropen:pigmenttray']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
