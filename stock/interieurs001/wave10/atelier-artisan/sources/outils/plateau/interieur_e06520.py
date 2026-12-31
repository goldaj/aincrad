"""E06520 — Atelier des coussins brodés à motifs ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E06520', 'entrance_id': '106520', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+10', 'plan_x': '341.010000000', 'plan_z': '2781.270000000', 'game_x': '3175.010009766', 'game_y': '0.639999986', 'game_z': '2563.270019531', 'angle_rad': '-0.428478313', 'sx': '1.375000000', 'sy': '0.984708786', 'sz': '1.102586184', 'threshold_x': '3177.355535126', 'threshold_z': '2568.404925537', 'outward_x': '0.415487159', 'outward_z': '0.909599044', 'shell_width': '22.880000007', 'shell_depth': '11.290482524', 'ground_storey_height': '3.770449942', 'upper_storey_height': '3.062444324', 'storeys': '2', 'door_width': '3.107500001', 'door_height': '2.700071491', 'door_local_x': '0.000000000', 'door_local_z': '5.645241262', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=120
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
