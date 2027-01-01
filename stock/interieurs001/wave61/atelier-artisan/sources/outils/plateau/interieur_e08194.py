"""E08194 — Maison-atelier de treillis à nervures courtes en diagonale ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E08194', 'entrance_id': '108194', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+11', 'plan_x': '-2031.930000000', 'plan_z': '3079.260000000', 'game_x': '802.070007324', 'game_y': '0.269999981', 'game_z': '2861.260009766', 'angle_rad': '-0.062133722', 'sx': '0.807777793', 'sy': '1.099573374', 'sz': '1.149137910', 'threshold_x': '802.435341263', 'threshold_z': '2867.132242432', 'outward_x': '0.062093751', 'outward_z': '0.998070321', 'shell_width': '13.441422476', 'shell_depth': '11.767172196', 'ground_storey_height': '3.948567985', 'upper_storey_height': '3.419673193', 'storeys': '3', 'door_width': '1.825577812', 'door_height': '3.015030191', 'door_local_x': '0.000000000', 'door_local_z': '5.883586098', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=233
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
