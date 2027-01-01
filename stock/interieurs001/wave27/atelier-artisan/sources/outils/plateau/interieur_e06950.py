"""E06950 — Maison-atelier de pliage des petites enveloppes à cordon ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E06950', 'entrance_id': '106950', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1780.120000000', 'plan_z': '2852.930000000', 'game_x': '1053.880004883', 'game_y': '0.560000002', 'game_z': '2634.929931641', 'angle_rad': '0.620639106', 'sx': '1.382222180', 'sy': '1.029332519', 'sz': '0.868965518', 'threshold_x': '1051.292605591', 'threshold_z': '2638.549308167', 'outward_x': '-0.581555197', 'outward_z': '0.813506947', 'shell_width': '23.000177068', 'shell_depth': '8.898206905', 'ground_storey_height': '4.149239382', 'upper_storey_height': '3.201224133', 'storeys': '2', 'door_width': '3.123822126', 'door_height': '2.822429766', 'door_local_x': '0.000000000', 'door_local_z': '4.449103453', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=206
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
