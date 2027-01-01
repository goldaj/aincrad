"""E08789 — Maison-atelier de petits gâteaux à trois noix et deux bandes ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E08789', 'entrance_id': '108789', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1703.090000000', 'plan_z': '3176.020000000', 'game_x': '1130.910034180', 'game_y': '0.149999991', 'game_z': '2958.020019531', 'angle_rad': '-2.524793317', 'sx': '1.397222270', 'sy': '1.092506528', 'sz': '1.088793124', 'threshold_x': '1134.134546814', 'threshold_z': '2953.472612000', 'outward_x': '0.578427238', 'outward_z': '-0.815733982', 'shell_width': '23.249778567', 'shell_depth': '11.149241586', 'ground_storey_height': '3.923190942', 'upper_storey_height': '3.397695302', 'storeys': '3', 'door_width': '3.157722329', 'door_height': '2.995652900', 'door_local_x': '0.000000000', 'door_local_z': '5.574620793', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
