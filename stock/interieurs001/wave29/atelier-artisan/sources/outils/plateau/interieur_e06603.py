"""E06603 — Maison-atelier de montage des pots à col conique ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E06603', 'entrance_id': '106603', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '794.180000000', 'plan_z': '2794.970000000', 'game_x': '3628.179931641', 'game_y': '0.622120023', 'game_z': '2576.969970703', 'angle_rad': '-0.502480293', 'sx': '0.922222199', 'sy': '1.163429379', 'sz': '0.906896555', 'threshold_x': '3630.416153259', 'threshold_z': '2581.039324951', 'outward_x': '0.481600723', 'outward_z': '0.876390748', 'shell_width': '15.345777387', 'shell_depth': '9.286620725', 'ground_storey_height': '4.177874902', 'upper_storey_height': '3.618265370', 'storeys': '3', 'door_width': '2.084222169', 'door_height': '3.190123358', 'door_local_x': '0.000000000', 'door_local_z': '4.643310363', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=95
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
