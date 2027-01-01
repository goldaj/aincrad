"""E09669 — Maison-atelier de montage des supports de brosse et cuvette ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E09669', 'entrance_id': '109669', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+12', 'plan_x': '1513.400000000', 'plan_z': '3302.570000000', 'game_x': '4347.399902344', 'game_y': '0.000000000', 'game_z': '3084.570068359', 'angle_rad': '-2.454107450', 'sx': '1.072777789', 'sy': '1.131384730', 'sz': '1.143103430', 'threshold_x': '4351.113993530', 'threshold_z': '3080.046850281', 'outward_x': '0.634595645', 'outward_z': '-0.772844336', 'shell_width': '17.851022405', 'shell_depth': '11.705379127', 'ground_storey_height': '4.062802567', 'upper_storey_height': '3.518606511', 'storeys': '3', 'door_width': '2.424477803', 'door_height': '3.102256931', 'door_local_x': '0.000000000', 'door_local_z': '5.852689564', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=374
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
