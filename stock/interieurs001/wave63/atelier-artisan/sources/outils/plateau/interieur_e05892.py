"""E05892 — Maison-atelier de bols à pied bas et trois pastilles ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E05892', 'entrance_id': '105892', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+09', 'plan_x': '2090.420000000', 'plan_z': '2677.580000000', 'game_x': '4924.419921875', 'game_y': '0.769999981', 'game_z': '2459.580078125', 'angle_rad': '-2.879269665', 'sx': '0.766111081', 'sy': '1.150754929', 'sz': '0.935344818', 'threshold_x': '4925.661819229', 'threshold_z': '2454.954942322', 'outward_x': '0.259324769', 'outward_z': '-0.965790176', 'shell_width': '12.748088391', 'shell_depth': '9.577930932', 'ground_storey_height': '4.132360949', 'upper_storey_height': '3.578847828', 'storeys': '3', 'door_width': '1.731411044', 'door_height': '3.155370014', 'door_local_x': '0.000000000', 'door_local_z': '4.788965466', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
