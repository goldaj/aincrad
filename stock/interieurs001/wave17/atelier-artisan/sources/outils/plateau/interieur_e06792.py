"""E06792 — Atelier des couturiers de coussins de banc courts ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E06792', 'entrance_id': '106792', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+10', 'plan_x': '453.490000000', 'plan_z': '2825.770000000', 'game_x': '3287.489990234', 'game_y': '0.588919997', 'game_z': '2607.770019531', 'angle_rad': '-2.482556340', 'sx': '0.846111103', 'sy': '0.960857749', 'sz': '0.854310354', 'threshold_x': '3290.168474426', 'threshold_z': '2604.311956177', 'outward_x': '0.612355263', 'outward_z': '-0.790582717', 'shell_width': '14.079288760', 'shell_depth': '8.748138026', 'ground_storey_height': '3.679124321', 'upper_storey_height': '2.988267599', 'storeys': '2', 'door_width': '1.912211094', 'door_height': '2.634671948', 'door_local_x': '0.000000000', 'door_local_z': '4.374069013', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=101
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
