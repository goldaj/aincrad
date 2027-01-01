"""E08962 — Maison-atelier de présentation des petites coupes de fruits en quartiers ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E08962', 'entrance_id': '108962', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2450.210000000', 'plan_z': '3202.600000000', 'game_x': '383.790008545', 'game_y': '0.119999997', 'game_z': '2984.600097656', 'angle_rad': '-2.828306055', 'sx': '0.968333342', 'sy': '0.987955391', 'sz': '0.908620670', 'threshold_x': '385.223736572', 'threshold_z': '2980.174398804', 'outward_x': '0.308186921', 'outward_z': '-0.951325823', 'shell_width': '16.113066814', 'shell_depth': '9.304275660', 'ground_storey_height': '3.691989298', 'upper_storey_height': '3.072541267', 'storeys': '3', 'door_width': '2.188433353', 'door_height': '2.708973683', 'door_local_x': '0.000000000', 'door_local_z': '4.652137830', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=258
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
