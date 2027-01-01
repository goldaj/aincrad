"""E06885 — Maison-atelier de bourses à cordon en croix et médaillon ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E06885', 'entrance_id': '106885', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+10', 'plan_x': '2377.110000000', 'plan_z': '2842.530000000', 'game_x': '5211.109863281', 'game_y': '0.569999993', 'game_z': '2624.530029297', 'angle_rad': '-2.953097094', 'sx': '0.848333344', 'sy': '1.081692934', 'sz': '1.120689633', 'threshold_x': '5212.185044327', 'threshold_z': '2618.893732910', 'outward_x': '0.187381315', 'outward_z': '-0.982287251', 'shell_width': '14.116266840', 'shell_depth': '11.475861839', 'ground_storey_height': '3.884359326', 'upper_storey_height': '3.364065025', 'storeys': '3', 'door_width': '1.917233357', 'door_height': '2.966002025', 'door_local_x': '0.000000000', 'door_local_z': '5.737930920', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=194
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
