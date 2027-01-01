"""E08922 — Maison-atelier de présentation des petites planches de fruits ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E08922', 'entrance_id': '108922', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+11', 'plan_x': '-2263.860000000', 'plan_z': '3196.140000000', 'game_x': '570.140014648', 'game_y': '0.127439991', 'game_z': '2978.139892578', 'angle_rad': '0.340862783', 'sx': '0.712777800', 'sy': '1.025467157', 'sz': '0.968103431', 'threshold_x': '568.482991486', 'threshold_z': '2982.811406860', 'outward_x': '-0.334300361', 'outward_z': '0.942466588', 'shell_width': '11.860622600', 'shell_depth': '9.913379132', 'ground_storey_height': '3.682452562', 'upper_storey_height': '3.189202859', 'storeys': '3', 'door_width': '1.610877829', 'door_height': '2.811830945', 'door_local_x': '0.000000000', 'door_local_z': '4.956689566', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=315
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
