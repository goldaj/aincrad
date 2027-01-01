"""E08234 — Maison-atelier de pains ovales à deux traits en V ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E08234', 'entrance_id': '108234', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+11', 'plan_x': '-2312.950000000', 'plan_z': '3084.780000000', 'game_x': '521.049987793', 'game_y': '0.262879997', 'game_z': '2866.780029297', 'angle_rad': '-2.746624640', 'sx': '0.761666679', 'sy': '1.011934519', 'sz': '0.870689635', 'threshold_x': '522.765304565', 'threshold_z': '2862.665319519', 'outward_x': '0.384778665', 'outward_z': '-0.923008873', 'shell_width': '12.674133537', 'shell_depth': '8.915861862', 'ground_storey_height': '3.781599297', 'upper_storey_height': '3.147116354', 'storeys': '3', 'door_width': '1.721366694', 'door_height': '2.774724451', 'door_local_x': '0.000000000', 'door_local_z': '4.457930931', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
