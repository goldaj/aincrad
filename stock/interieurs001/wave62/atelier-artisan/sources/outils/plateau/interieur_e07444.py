"""E07444 — Maison-atelier de cahiers à deux plaques de titre ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E07444', 'entrance_id': '107444', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+10', 'plan_x': '-507.430000000', 'plan_z': '2938.000000000', 'game_x': '2326.570068359', 'game_y': '0.449999988', 'game_z': '2720.000000000', 'angle_rad': '0.315904596', 'sx': '0.698333329', 'sy': '1.122684836', 'sz': '0.856034506', 'threshold_x': '2325.208405762', 'threshold_z': '2724.166012268', 'outward_x': '-0.310676431', 'outward_z': '0.950515731', 'shell_width': '11.620266597', 'shell_depth': '8.765793346', 'ground_storey_height': '4.031561247', 'upper_storey_height': '3.491549841', 'storeys': '3', 'door_width': '1.578233324', 'door_height': '3.078401821', 'door_local_x': '0.000000000', 'door_local_z': '4.382896673', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=204
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
