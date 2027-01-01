"""E07877 — Maison-atelier de préparation des plis à rabat court ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E07877', 'entrance_id': '107877', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1059.670000000', 'plan_z': '3020.600000000', 'game_x': '1774.329956055', 'game_y': '0.349599987', 'game_z': '2802.600097656', 'angle_rad': '3.058689518', 'sx': '1.200000022', 'sy': '1.051455021', 'sz': '1.105172365', 'threshold_x': '1773.861387253', 'threshold_z': '2796.961049194', 'outward_x': '-0.082808204', 'outward_z': '-0.996565503', 'shell_width': '19.968000360', 'shell_depth': '11.316965013', 'ground_storey_height': '3.929287413', 'upper_storey_height': '3.270025115', 'storeys': '3', 'door_width': '2.712000049', 'door_height': '2.883089667', 'door_local_x': '0.000000000', 'door_local_z': '5.658482507', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=163
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
