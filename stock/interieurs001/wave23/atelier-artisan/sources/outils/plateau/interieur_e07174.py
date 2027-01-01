"""E07174 — Maison-atelier de finition des textiles à nœud ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E07174', 'entrance_id': '107174', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1881.860000000', 'plan_z': '2894.140000000', 'game_x': '4715.859863281', 'game_y': '0.505439997', 'game_z': '2676.139892578', 'angle_rad': '-2.922379293', 'sx': '1.247222187', 'sy': '0.992018819', 'sz': '0.900862091', 'threshold_x': '4716.862887421', 'threshold_z': '2671.637859192', 'outward_x': '0.217461876', 'outward_z': '-0.976068815', 'shell_width': '20.753777189', 'shell_depth': '9.224827811', 'ground_storey_height': '3.998827859', 'upper_storey_height': '3.085178527', 'storeys': '2', 'door_width': '2.818722142', 'door_height': '2.720115601', 'door_local_x': '0.000000000', 'door_local_z': '4.612413905', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=214
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
