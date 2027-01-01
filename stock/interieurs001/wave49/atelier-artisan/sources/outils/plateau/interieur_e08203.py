"""E08203 — Maison-atelier de préparation des petits pains tressés à deux cordons plats ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E08203', 'entrance_id': '108203', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+11', 'plan_x': '1022.740000000', 'plan_z': '3080.640000000', 'game_x': '3856.739990234', 'game_y': '0.269999981', 'game_z': '2862.639892578', 'angle_rad': '-0.191637155', 'sx': '1.254999995', 'sy': '1.049164057', 'sz': '1.167241384', 'threshold_x': '3857.878269577', 'threshold_z': '2868.506765137', 'outward_x': '0.190466334', 'outward_z': '0.981693728', 'shell_width': '20.883199912', 'shell_depth': '11.952551775', 'ground_storey_height': '4.017249173', 'upper_storey_height': '3.262900217', 'storeys': '2', 'door_width': '2.836299988', 'door_height': '2.876807844', 'door_local_x': '0.000000000', 'door_local_z': '5.976275887', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
