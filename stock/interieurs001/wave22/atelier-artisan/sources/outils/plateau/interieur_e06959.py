"""E06959 — Maison-atelier de fabrication des petits chevalets d’écriture ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E06959', 'entrance_id': '106959', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+10', 'plan_x': '486.680000000', 'plan_z': '2854.790000000', 'game_x': '3320.679931641', 'game_y': '0.552839994', 'game_z': '2636.790039062', 'angle_rad': '-2.447126154', 'sx': '0.935555539', 'sy': '0.955440521', 'sz': '0.945689639', 'threshold_x': '3323.778649292', 'threshold_z': '2633.069522400', 'outward_x': '0.639975592', 'outward_z': '-0.768395238', 'shell_width': '15.567644175', 'shell_depth': '9.683861899', 'ground_storey_height': '3.658381756', 'upper_storey_height': '2.971420021', 'storeys': '2', 'door_width': '2.114355519', 'door_height': '2.619817909', 'door_local_x': '0.000000000', 'door_local_z': '4.841930949', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
