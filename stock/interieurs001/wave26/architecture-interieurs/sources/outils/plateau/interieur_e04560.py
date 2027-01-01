"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04560'
SCENE='E04560'
ROW={'origin': 'E04560', 'entrance_id': '104560', 'model': 'Cite4', 'sx': '1.310000028', 'sy': '0.982640803', 'sz': '1.187931046', 'shell_width': '21.798400459', 'shell_depth': '12.164413913', 'ground_storey_height': '3.762531634', 'upper_storey_height': '3.056012897', 'storeys': '2', 'door_width': '2.960600062', 'door_height': '2.694401081', 'door_local_x': '0.000000000', 'threshold_x': '1708.920417786', 'threshold_z': '2250.138528442', 'outward_x': '0.374930202', 'outward_z': '0.927053043'}
PROFILE=['Salle des boîtes de couture du foyer', 'Salle des boîtes de couture du foyer', 'occupants partagent textile et souvenirs', 'boîtes_de_couture_du_foyer', 'textile', 'effets', 'souvenirs', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:sewingbox:memorybox']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
