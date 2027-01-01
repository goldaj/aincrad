"""E09894 — Maison-atelier de réparation des petits coffrets de toilette ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E09894', 'entrance_id': '109894', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+12', 'plan_x': '-2253.630000000', 'plan_z': '3338.510000000', 'game_x': '580.369995117', 'game_y': '-0.049999997', 'game_z': '3120.510009766', 'angle_rad': '0.324805771', 'sx': '1.202777779', 'sy': '1.013306141', 'sz': '1.102586215', 'threshold_x': '578.568459015', 'threshold_z': '3125.860076904', 'outward_x': '-0.319124719', 'outward_z': '0.947712728', 'shell_width': '20.014222246', 'shell_depth': '11.290482845', 'ground_storey_height': '4.084637054', 'upper_storey_height': '3.151382098', 'storeys': '2', 'door_width': '2.718277781', 'door_height': '2.778485438', 'door_local_x': '0.000000000', 'door_local_z': '5.645241422', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=308
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
