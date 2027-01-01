"""E08062 — Maison-atelier de pains ovales à deux grains sur une entaille courte ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08062', 'entrance_id': '108062', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+11', 'plan_x': '2432.070000000', 'plan_z': '3055.140000000', 'game_x': '5266.069824219', 'game_y': '0.301439971', 'game_z': '2837.139892578', 'angle_rad': '-2.525840469', 'sx': '0.724999980', 'sy': '1.034157872', 'sz': '1.175862045', 'threshold_x': '5269.547050781', 'threshold_z': '2832.225192566', 'outward_x': '0.577572724', 'outward_z': '-0.816339236', 'shell_width': '12.063999659', 'shell_depth': '12.040827343', 'ground_storey_height': '3.713660919', 'upper_storey_height': '3.216230983', 'storeys': '3', 'door_width': '1.638499954', 'door_height': '2.835660886', 'door_local_x': '0.000000000', 'door_local_z': '6.020413672', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=209
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
