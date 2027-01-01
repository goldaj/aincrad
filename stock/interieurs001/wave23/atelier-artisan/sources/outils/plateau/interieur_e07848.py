"""E07848 — Maison-atelier de préparation des notes cachetées ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E07848', 'entrance_id': '107848', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+10', 'plan_x': '-2448.760000000', 'plan_z': '3014.980000000', 'game_x': '385.239990234', 'game_y': '0.352079988', 'game_z': '2796.979980469', 'angle_rad': '-2.899515480', 'sx': '1.374444459', 'sy': '1.050832272', 'sz': '1.201724103', 'threshold_x': '386.714944458', 'threshold_z': '2791.006556396', 'outward_x': '0.239719750', 'outward_z': '-0.970842130', 'shell_width': '22.870755805', 'shell_depth': '12.305654815', 'ground_storey_height': '4.023636768', 'upper_storey_height': '3.268088365', 'storeys': '2', 'door_width': '3.106244478', 'door_height': '2.881382089', 'door_local_x': '0.000000000', 'door_local_z': '6.152827408', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
