"""E05937 — Maison-atelier de plaques en relief à branches rayonnantes ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E05937', 'entrance_id': '105937', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2131.990000000', 'plan_z': '2685.000000000', 'game_x': '702.010009766', 'game_y': '0.761999965', 'game_z': '2467.000000000', 'angle_rad': '2.949431900', 'sx': '1.319444497', 'sy': '0.987530470', 'sz': '1.125000008', 'threshold_x': '700.909963150', 'threshold_z': '2461.346019287', 'outward_x': '-0.190980321', 'outward_z': '-0.981593866', 'shell_width': '21.955556438', 'shell_depth': '11.520000080', 'ground_storey_height': '3.546221917', 'upper_storey_height': '3.071219761', 'storeys': '3', 'door_width': '2.981944564', 'door_height': '2.707808548', 'door_local_x': '0.000000000', 'door_local_z': '5.760000040', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
