"""E07321 — Maison-atelier de cahiers à double fenêtre de couverture ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E07321', 'entrance_id': '107321', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+10', 'plan_x': '-2389.080000000', 'plan_z': '2918.760000000', 'game_x': '444.920013428', 'game_y': '0.469999999', 'game_z': '2700.760009766', 'angle_rad': '-2.855882241', 'sx': '1.059444405', 'sy': '1.004501343', 'sz': '1.187068918', 'threshold_x': '446.632973328', 'threshold_z': '2694.928600464', 'outward_x': '0.281839136', 'outward_z': '-0.959461673', 'shell_width': '17.629154893', 'shell_depth': '12.155585722', 'ground_storey_height': '3.607164322', 'upper_storey_height': '3.123999176', 'storeys': '3', 'door_width': '2.394344354', 'door_height': '2.754342682', 'door_local_x': '0.000000000', 'door_local_z': '6.077792861', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=178
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
