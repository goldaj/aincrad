"""E07250 — Maison-atelier de supports pour tablettes à deux traverses ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E07250', 'entrance_id': '107250', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+10', 'plan_x': '1856.740000000', 'plan_z': '2907.940000000', 'game_x': '4690.740234375', 'game_y': '0.480239987', 'game_z': '2689.939941406', 'angle_rad': '0.243647962', 'sx': '0.951111122', 'sy': '1.040647149', 'sz': '1.113793065', 'threshold_x': '4689.364508820', 'threshold_z': '2695.474131470', 'outward_x': '-0.241244441', 'outward_z': '0.970464384', 'shell_width': '15.826489070', 'shell_depth': '11.405240982', 'ground_storey_height': '3.736963912', 'upper_storey_height': '3.236412634', 'storeys': '3', 'door_width': '2.149511136', 'door_height': '2.853454483', 'door_local_x': '0.000000000', 'door_local_z': '5.702620491', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
