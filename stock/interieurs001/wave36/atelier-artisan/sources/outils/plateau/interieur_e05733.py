"""E05733 — Maison-atelier de montage des petits tirants à deux poignées courbes ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E05733', 'entrance_id': '105733', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1752.240000000', 'plan_z': '2651.390000000', 'game_x': '1081.760009766', 'game_y': '0.806439996', 'game_z': '2433.389892578', 'angle_rad': '0.623606105', 'sx': '0.971666677', 'sy': '1.086920142', 'sz': '0.887931054', 'threshold_x': '1079.105177917', 'threshold_z': '2437.080402832', 'outward_x': '-0.583966308', 'outward_z': '0.811777895', 'shell_width': '16.168533508', 'shell_depth': '9.092413998', 'ground_storey_height': '4.161817224', 'upper_storey_height': '3.380321642', 'storeys': '2', 'door_width': '2.195966690', 'door_height': '2.980335030', 'door_local_x': '0.000000000', 'door_local_z': '4.546206999', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=43
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
