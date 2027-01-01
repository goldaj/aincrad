"""E06530 — Maison-atelier de couture des pochettes à double sangle fine ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E06530', 'entrance_id': '106530', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+10', 'plan_x': '-658.180000000', 'plan_z': '2782.820000000', 'game_x': '2175.820068359', 'game_y': '0.639999986', 'game_z': '2564.820068359', 'angle_rad': '-2.764950623', 'sx': '1.006111127', 'sy': '0.978651822', 'sz': '0.881034476', 'threshold_x': '2177.479176025', 'threshold_z': '2560.625363464', 'outward_x': '0.367799957', 'outward_z': '-0.929904937', 'shell_width': '16.741689153', 'shell_depth': '9.021793038', 'ground_storey_height': '3.747257825', 'upper_storey_height': '3.043607165', 'storeys': '2', 'door_width': '2.273811147', 'door_height': '2.683463295', 'door_local_x': '0.000000000', 'door_local_z': '4.510896519', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=130
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
