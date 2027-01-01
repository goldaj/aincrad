"""E05215 — Maison-atelier de montage de petits escabeaux à marche étroite ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E05215', 'entrance_id': '105215', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+09', 'plan_x': '2008.790000000', 'plan_z': '2568.010000000', 'game_x': '4842.790039062', 'game_y': '0.909999967', 'game_z': '2350.010009766', 'angle_rad': '0.303861836', 'sx': '0.844999998', 'sy': '1.086107016', 'sz': '1.211206943', 'threshold_x': '4840.934540863', 'threshold_z': '2355.927292480', 'outward_x': '-0.299207347', 'outward_z': '0.954188118', 'shell_width': '14.060799969', 'shell_depth': '12.402759096', 'ground_storey_height': '4.158703763', 'upper_storey_height': '3.377792819', 'storeys': '2', 'door_width': '1.909699996', 'door_height': '2.978105437', 'door_local_x': '0.000000000', 'door_local_z': '6.201379548', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
