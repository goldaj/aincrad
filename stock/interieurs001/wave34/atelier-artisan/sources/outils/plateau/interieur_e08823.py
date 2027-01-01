"""E08823 — Maison-atelier de sculpture de petits poissons en bois à nageoires ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E08823', 'entrance_id': '108823', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1222.330000000', 'plan_z': '3181.250000000', 'game_x': '1611.670043945', 'game_y': '0.149999991', 'game_z': '2963.250000000', 'angle_rad': '0.429001947', 'sx': '1.029999996', 'sy': '0.926615238', 'sz': '0.938793113', 'threshold_x': '1609.670665741', 'threshold_z': '2967.621051331', 'outward_x': '-0.415963399', 'outward_z': '0.909381356', 'shell_width': '17.139199935', 'shell_depth': '9.613241480', 'ground_storey_height': '3.327475320', 'upper_storey_height': '2.881773391', 'storeys': '3', 'door_width': '2.327799991', 'door_height': '2.540778983', 'door_local_x': '0.000000000', 'door_local_z': '4.806620740', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=357
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
