"""E05499 — Maison-atelier de tournage de petites colonnes en sablier ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E05499', 'entrance_id': '105499', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+10_+09', 'plan_x': '-102.600000000', 'plan_z': '2613.350000000', 'game_x': '2731.399902344', 'game_y': '0.849999964', 'game_z': '2395.350097656', 'angle_rad': '-0.448898683', 'sx': '0.772777773', 'sy': '0.965840340', 'sz': '1.019827610', 'threshold_x': '2733.665903015', 'threshold_z': '2400.054296265', 'outward_x': '0.433973593', 'outward_z': '0.900925591', 'shell_width': '12.859022141', 'shell_depth': '10.443034729', 'ground_storey_height': '3.468332660', 'upper_storey_height': '3.003763456', 'storeys': '3', 'door_width': '1.746477767', 'door_height': '2.648334211', 'door_local_x': '0.000000000', 'door_local_z': '5.221517365', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=89
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
