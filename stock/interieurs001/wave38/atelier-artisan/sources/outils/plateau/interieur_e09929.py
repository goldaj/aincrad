"""E09929 — Maison-atelier de montage des plateaux de repas avec trois petites portions ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E09929', 'entrance_id': '109929', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+12', 'plan_x': '753.630000000', 'plan_z': '3343.840000000', 'game_x': '3587.629882812', 'game_y': '-0.053359997', 'game_z': '3125.840087891', 'angle_rad': '-2.922728359', 'sx': '0.985555533', 'sy': '1.011155963', 'sz': '1.041379284', 'threshold_x': '3588.787542801', 'threshold_z': '3120.635419312', 'outward_x': '0.217121151', 'outward_z': '-0.976144664', 'shell_width': '16.399644076', 'shell_depth': '10.663723865', 'ground_storey_height': '3.631061063', 'upper_storey_height': '3.144695045', 'storeys': '3', 'door_width': '2.227355506', 'door_height': '2.772589650', 'door_local_x': '0.000000000', 'door_local_z': '5.331861932', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=354
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
