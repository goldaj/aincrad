"""E08162 — Maison-atelier de préparation des pots de fleurs à trois boutons ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E08162', 'entrance_id': '108162', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1789.750000000', 'plan_z': '3071.810000000', 'game_x': '4623.750000000', 'game_y': '0.284759998', 'game_z': '2853.810058594', 'angle_rad': '0.388161229', 'sx': '0.929444440', 'sy': '1.041030288', 'sz': '1.024137944', 'threshold_x': '4621.765370331', 'threshold_z': '2858.663556519', 'outward_x': '-0.378487077', 'outward_z': '0.925606575', 'shell_width': '15.465955483', 'shell_depth': '10.487172551', 'ground_storey_height': '3.890330185', 'upper_storey_height': '3.237604195', 'storeys': '3', 'door_width': '2.100544435', 'door_height': '2.854505049', 'door_local_x': '0.000000000', 'door_local_z': '5.243586276', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=190
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
