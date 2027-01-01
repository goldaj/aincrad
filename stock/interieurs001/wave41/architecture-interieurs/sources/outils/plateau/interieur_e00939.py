"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00939'
SCENE='E00939'
ROW={'origin': 'E00939', 'entrance_id': '100939', 'model': 'Cite4', 'sx': '1.051666699', 'sy': '1.054047942', 'sz': '0.834482743', 'shell_width': '17.499733869', 'shell_depth': '8.545103290', 'ground_storey_height': '4.035949571', 'upper_storey_height': '3.278089100', 'storeys': '2', 'door_width': '2.376766739', 'door_height': '2.890199457', 'door_local_x': '0.000000000', 'threshold_x': '2091.362774506', 'threshold_z': '1523.496038208', 'outward_x': '-0.521307554', 'outward_z': '0.853368874'}
PROFILE=['Maison des gardes de petites places', 'Maison des gardes de petites places', 'occupants partagent carte et lettres', 'maison_des_gardes_de_petites_places', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:routeboard:bell']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
