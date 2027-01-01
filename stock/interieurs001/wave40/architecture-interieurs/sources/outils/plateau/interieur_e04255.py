"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04255'
SCENE='E04255'
ROW={'origin': 'E04255', 'entrance_id': '104255', 'model': 'Cite11', 'sx': '1.138888862', 'sy': '1.125258446', 'sz': '1.100862099', 'shell_width': '18.951110659', 'shell_depth': '11.272827897', 'ground_storey_height': '4.040803079', 'upper_storey_height': '3.499553766', 'storeys': '3', 'door_width': '2.573888828', 'door_height': '3.085458658', 'door_local_x': '0.000000000', 'threshold_x': '3183.038373108', 'threshold_z': '2199.978669434', 'outward_x': '-0.275301809', 'outward_z': '0.961357849'}
PROFILE=['Maison des apprentis de route', 'Maison des apprentis de route', 'occupants partagent carte et lettres', 'maison_des_apprentis_de_route', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:routeboard:gameboard']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
