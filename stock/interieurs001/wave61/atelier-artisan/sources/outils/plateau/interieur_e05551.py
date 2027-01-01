"""E05551 — Maison-atelier de supports d’anneaux à double tige inclinée ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E05551', 'entrance_id': '105551', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+09', 'plan_x': '2262.400000000', 'plan_z': '2620.470000000', 'game_x': '5096.399902344', 'game_y': '0.839999974', 'game_z': '2402.469970703', 'angle_rad': '-2.870193964', 'sx': '1.060555549', 'sy': '1.052453518', 'sz': '1.106034519', 'threshold_x': '5097.918007050', 'threshold_z': '2397.014353638', 'outward_x': '0.268079191', 'outward_z': '-0.963396879', 'shell_width': '17.647644341', 'shell_depth': '11.325793475', 'ground_storey_height': '3.779360583', 'upper_storey_height': '3.273130441', 'storeys': '3', 'door_width': '2.396855541', 'door_height': '2.885827546', 'door_local_x': '0.000000000', 'door_local_z': '5.662896738', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=55
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
