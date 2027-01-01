"""E07304 — Maison-atelier de montage des pupitres de commande ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E07304', 'entrance_id': '107304', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2086.170000000', 'plan_z': '2915.970000000', 'game_x': '747.830017090', 'game_y': '0.469999999', 'game_z': '2697.969970703', 'angle_rad': '3.088534642', 'sx': '0.951111103', 'sy': '0.975934863', 'sz': '0.881896572', 'threshold_x': '747.590556107', 'threshold_z': '2693.461014404', 'outward_x': '-0.053033120', 'outward_z': '-0.998592754', 'shell_width': '15.826488760', 'shell_depth': '9.030620902', 'ground_storey_height': '3.933993433', 'upper_storey_height': '3.035157424', 'storeys': '2', 'door_width': '2.149511094', 'door_height': '2.676013395', 'door_local_x': '0.000000000', 'door_local_z': '4.515310451', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=183
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
