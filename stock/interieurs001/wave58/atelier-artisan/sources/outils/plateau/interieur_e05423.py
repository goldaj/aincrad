"""E05423 — Maison-atelier de tournage de poignées à gorge centrale ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E05423', 'entrance_id': '105423', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2075.830000000', 'plan_z': '2601.440000000', 'game_x': '758.169982910', 'game_y': '0.870000005', 'game_z': '2383.439941406', 'angle_rad': '-0.228114533', 'sx': '0.851666695', 'sy': '1.029711127', 'sz': '1.224137978', 'threshold_x': '759.587342987', 'threshold_z': '2389.545162964', 'outward_x': '0.226141304', 'outward_z': '0.974094508', 'shell_width': '14.171733813', 'shell_depth': '12.535172892', 'ground_storey_height': '3.848030483', 'upper_storey_height': '3.202401606', 'storeys': '3', 'door_width': '1.924766732', 'door_height': '2.823467911', 'door_local_x': '0.000000000', 'door_local_z': '6.267586446', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=110
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
