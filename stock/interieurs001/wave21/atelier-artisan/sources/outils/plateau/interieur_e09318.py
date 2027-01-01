"""E09318 — Maison-atelier de restauration de petites sacoches ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E09318', 'entrance_id': '109318', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1949.780000000', 'plan_z': '3253.340000000', 'game_x': '4783.779785156', 'game_y': '0.058639999', 'game_z': '3035.340087891', 'angle_rad': '0.447676968', 'sx': '0.752777766', 'sy': '0.978272200', 'sz': '1.032758647', 'threshold_x': '4781.490874329', 'threshold_z': '3040.106734009', 'outward_x': '-0.432872595', 'outward_z': '0.901455111', 'shell_width': '12.526222018', 'shell_depth': '10.575448547', 'ground_storey_height': '3.512975469', 'upper_storey_height': '3.042426541', 'storeys': '3', 'door_width': '1.701277750', 'door_height': '2.682422371', 'door_local_x': '0.000000000', 'door_local_z': '5.287724274', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=259
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
