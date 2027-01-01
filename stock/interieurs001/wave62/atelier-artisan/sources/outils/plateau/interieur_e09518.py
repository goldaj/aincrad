"""E09518 — Maison-atelier de plateaux de collation à coupe et deux petites noix ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E09518', 'entrance_id': '109518', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+11', 'plan_x': '951.740000000', 'plan_z': '3281.020000000', 'game_x': '3785.739990234', 'game_y': '0.020000000', 'game_z': '3063.020019531', 'angle_rad': '2.578898489', 'sx': '1.364999964', 'sy': '0.986366987', 'sz': '0.971551741', 'threshold_x': '3783.086341858', 'threshold_z': '3058.812614441', 'outward_x': '-0.533466912', 'outward_z': '-0.845820935', 'shell_width': '22.713599402', 'shell_depth': '9.948689823', 'ground_storey_height': '3.686053431', 'upper_storey_height': '3.067601330', 'storeys': '3', 'door_width': '3.084899919', 'door_height': '2.704618279', 'door_local_x': '0.000000000', 'door_local_z': '4.974344912', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=320
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
