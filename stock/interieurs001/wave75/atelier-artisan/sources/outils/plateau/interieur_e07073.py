"""E07073 — Maison-atelier de porte-registres à deux jambes en Y ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E07073', 'entrance_id': '107073', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1819.720000000', 'plan_z': '2875.700000000', 'game_x': '4653.720214844', 'game_y': '0.519999981', 'game_z': '2657.699951172', 'angle_rad': '0.286408529', 'sx': '0.767777783', 'sy': '1.157875299', 'sz': '1.058620700', 'threshold_x': '4652.188977661', 'threshold_z': '2662.899298096', 'outward_x': '-0.282508883', 'outward_z': '0.959264682', 'shell_width': '12.775822306', 'shell_depth': '10.840275964', 'ground_storey_height': '4.157930200', 'upper_storey_height': '3.600992181', 'storeys': '3', 'door_width': '1.735177789', 'door_height': '3.174894071', 'door_local_x': '0.000000000', 'door_local_z': '5.420137982', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=243
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
