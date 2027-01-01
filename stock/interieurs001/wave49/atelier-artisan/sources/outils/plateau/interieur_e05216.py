"""E05216 — Maison-atelier de montage des petits chevalets de dessin à deux pieds ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E05216', 'entrance_id': '105216', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '832.490000000', 'plan_z': '2568.210000000', 'game_x': '3666.489990234', 'game_y': '0.909999967', 'game_z': '2350.209960938', 'angle_rad': '-0.540702990', 'sx': '1.158333354', 'sy': '1.006819725', 'sz': '1.229310307', 'threshold_x': '3669.729791870', 'threshold_z': '2355.606162109', 'outward_x': '0.514738825', 'outward_z': '0.857347037', 'shell_width': '19.274667016', 'shell_depth': '12.588137547', 'ground_storey_height': '3.615489633', 'upper_storey_height': '3.131209345', 'storeys': '3', 'door_width': '2.617833381', 'door_height': '2.760699686', 'door_local_x': '0.000000000', 'door_local_z': '6.294068774', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
