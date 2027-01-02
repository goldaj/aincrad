"""E06723 — Maison-atelier de bobines à fil rond et deux liserés étroits ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E06723', 'entrance_id': '106723', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+10', 'plan_x': '1406.350000000', 'plan_z': '2813.040000000', 'game_x': '4240.350097656', 'game_y': '0.609840035', 'game_z': '2595.040039062', 'angle_rad': '2.869321302', 'sx': '1.356666688', 'sy': '1.002737522', 'sz': '1.193965550', 'threshold_x': '4238.706163025', 'threshold_z': '2589.152126465', 'outward_x': '-0.268919809', 'outward_z': '-0.963162570', 'shell_width': '22.574933687', 'shell_depth': '12.226207234', 'ground_storey_height': '3.600830442', 'upper_storey_height': '3.118513694', 'storeys': '3', 'door_width': '3.066066715', 'door_height': '2.749506286', 'door_local_x': '0.000000000', 'door_local_z': '6.113103617', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=151
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
