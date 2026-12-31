"""E07136 — Atelier des blocs de cartes vierges ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E07136', 'entrance_id': '107136', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+10', 'plan_x': '1860.180000000', 'plan_z': '2887.600000000', 'game_x': '4694.180175781', 'game_y': '0.509999990', 'game_z': '2669.600097656', 'angle_rad': '0.222704005', 'sx': '0.863333349', 'sy': '0.997803628', 'sz': '1.197413737', 'threshold_x': '4692.826089478', 'threshold_z': '2675.579449463', 'outward_x': '-0.220867654', 'outward_z': '0.975303788', 'shell_width': '14.365866932', 'shell_depth': '12.261516667', 'ground_storey_height': '3.728792159', 'upper_storey_height': '3.103169284', 'storeys': '3', 'door_width': '1.951133369', 'door_height': '2.735977549', 'door_local_x': '0.000000000', 'door_local_z': '6.130758334', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=209
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
