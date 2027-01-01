"""E07225 — Maison-atelier de couture des petits coussins à trois bandes ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E07225', 'entrance_id': '107225', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1415.490000000', 'plan_z': '2901.630000000', 'game_x': '4249.490234375', 'game_y': '0.495480001', 'game_z': '2683.629882812', 'angle_rad': '-0.278729077', 'sx': '1.278333371', 'sy': '1.042523503', 'sz': '1.193103463', 'threshold_x': '4251.170942535', 'threshold_z': '2689.502813110', 'outward_x': '0.275133999', 'outward_z': '0.961405889', 'shell_width': '21.271467293', 'shell_depth': '12.217379458', 'ground_storey_height': '3.895910332', 'upper_storey_height': '3.242248095', 'storeys': '3', 'door_width': '2.889033418', 'door_height': '2.858599446', 'door_local_x': '0.000000000', 'door_local_z': '6.108689729', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
