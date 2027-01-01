"""E07883 — Maison-atelier de pots à feuilles rondes et trois tiges ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E07883', 'entrance_id': '107883', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1771.510000000', 'plan_z': '3021.760000000', 'game_x': '1062.489990234', 'game_y': '0.344960004', 'game_z': '2803.760009766', 'angle_rad': '-2.479938348', 'sx': '0.709999993', 'sy': '1.102072239', 'sz': '1.084482779', 'threshold_x': '1065.901605225', 'threshold_z': '2799.379174805', 'outward_x': '0.614422901', 'outward_z': '-0.788976868', 'shell_width': '11.814399890', 'shell_depth': '11.105103655', 'ground_storey_height': '4.118443957', 'upper_storey_height': '3.427444663', 'storeys': '3', 'door_width': '1.604599985', 'door_height': '3.021882079', 'door_local_x': '0.000000000', 'door_local_z': '5.552551827', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=202
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
