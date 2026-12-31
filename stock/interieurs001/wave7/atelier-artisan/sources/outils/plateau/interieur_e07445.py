"""E07445 — Boîtes de onguents de voyage ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E07445', 'entrance_id': '107445', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+10', 'plan_x': '-842.790000000', 'plan_z': '2938.250000000', 'game_x': '1991.209960938', 'game_y': '0.449999988', 'game_z': '2720.250000000', 'angle_rad': '-2.762332602', 'sx': '0.819999984', 'sy': '1.027027249', 'sz': '1.262068936', 'threshold_x': '1993.602331238', 'threshold_z': '2714.247389526', 'outward_x': '0.370233204', 'outward_z': '-0.928938843', 'shell_width': '13.644799732', 'shell_depth': '12.923585904', 'ground_storey_height': '3.688054852', 'upper_storey_height': '3.194054745', 'storeys': '3', 'door_width': '1.853199964', 'door_height': '2.816108718', 'door_local_x': '0.000000000', 'door_local_z': '6.461792952', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=216
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
