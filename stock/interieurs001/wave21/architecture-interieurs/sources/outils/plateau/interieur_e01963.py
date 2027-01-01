"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01963'
SCENE='E01963'
ROW={'origin': 'E01963', 'entrance_id': '101963', 'model': 'Cite7', 'sx': '1.086666658', 'sy': '1.040555835', 'sz': '0.999137940', 'shell_width': '18.082133194', 'shell_depth': '10.231172503', 'ground_storey_height': '3.736636003', 'upper_storey_height': '3.236128646', 'storeys': '3', 'door_width': '2.455866648', 'door_height': '2.853204099', 'door_local_x': '0.000000000', 'threshold_x': '1273.538266907', 'threshold_z': '1751.742564392', 'outward_x': '-0.639573183', 'outward_z': '0.768730215'}
PROFILE=['Maison des petites réparations textiles', 'Maison des petites réparations textiles', 'foyer prépare petits cadres de tissage', 'reparations_textiles', 'textile', 'effets', 'cordes', '594739', '9b826b', '9a7567', 'ded9ca', '44372c', 'bench:weavepanel:sewingbox']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
