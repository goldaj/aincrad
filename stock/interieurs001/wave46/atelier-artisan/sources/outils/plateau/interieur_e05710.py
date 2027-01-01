"""E05710 — Maison-atelier de montage de dessous-de-plat à cadre losange ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E05710', 'entrance_id': '105710', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+09', 'plan_x': '1496.340000000', 'plan_z': '2647.760000000', 'game_x': '4330.339843750', 'game_y': '0.810000002', 'game_z': '2429.760009766', 'angle_rad': '2.960951074', 'sx': '1.288888908', 'sy': '0.987528682', 'sz': '1.089655227', 'threshold_x': '4329.337510223', 'threshold_z': '2424.271753540', 'outward_x': '-0.179660751', 'outward_z': '-0.983728629', 'shell_width': '21.447111428', 'shell_depth': '11.158069528', 'ground_storey_height': '3.546215496', 'upper_storey_height': '3.071214200', 'storeys': '3', 'door_width': '2.912888932', 'door_height': '2.707803645', 'door_local_x': '0.000000000', 'door_local_z': '5.579034764', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
