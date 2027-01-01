"""E07293 — Maison-atelier de jardinières à deux petites arches ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E07293', 'entrance_id': '107293', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+10', 'plan_x': '722.710000000', 'plan_z': '2914.850000000', 'game_x': '3556.709960938', 'game_y': '0.472599983', 'game_z': '2696.850097656', 'angle_rad': '-0.185179435', 'sx': '0.747222209', 'sy': '0.961628973', 'sz': '0.892241367', 'threshold_x': '3557.551085129', 'threshold_z': '2701.340270691', 'outward_x': '0.184122903', 'outward_z': '0.982903228', 'shell_width': '12.433777558', 'shell_depth': '9.136551600', 'ground_storey_height': '3.453209644', 'upper_storey_height': '2.990666108', 'storeys': '3', 'door_width': '1.688722192', 'door_height': '2.636786645', 'door_local_x': '0.000000000', 'door_local_z': '4.568275800', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=183
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
