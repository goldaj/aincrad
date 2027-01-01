"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04269'
SCENE='E04269'
ROW={'origin': 'E04269', 'entrance_id': '104269', 'model': 'Cite7', 'sx': '1.397222255', 'sy': '1.121406674', 'sz': '1.241379335', 'shell_width': '23.249778315', 'shell_depth': '12.711724390', 'ground_storey_height': '4.026971368', 'upper_storey_height': '3.487574757', 'storeys': '3', 'door_width': '3.157722295', 'door_height': '3.074897101', 'door_local_x': '0.000000000', 'threshold_x': '2106.419616699', 'threshold_z': '2190.589405518', 'outward_x': '-0.454767877', 'outward_z': '-0.890610003'}
PROFILE=['Maison des flacons pour remèdes de jardin', 'Maison des flacons pour remèdes de jardin', 'occupants partagent herbier et effets', 'maison_des_flacons_pour_remèdes_de_jardin', 'herbier', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:bottle:herbbox']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
