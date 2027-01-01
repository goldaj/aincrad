"""E09010 — Atelier des mobiles de feuilles à deux bras ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E09010', 'entrance_id': '109010', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+11', 'plan_x': '1901.230000000', 'plan_z': '3208.980000000', 'game_x': '4735.229980469', 'game_y': '0.109999999', 'game_z': '2990.979980469', 'angle_rad': '-2.660405377', 'sx': '0.786111082', 'sy': '1.030875087', 'sz': '1.131034485', 'threshold_x': '4737.910192566', 'threshold_z': '2985.846663208', 'outward_x': '0.462831958', 'outward_z': '-0.886446038', 'shell_width': '13.080888412', 'shell_depth': '11.581793123', 'ground_storey_height': '3.947220707', 'upper_storey_height': '3.206021520', 'storeys': '2', 'door_width': '1.776611046', 'door_height': '2.826659488', 'door_local_x': '0.000000000', 'door_local_z': '5.790896561', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=372
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
