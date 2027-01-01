"""E07586 — Maison-atelier de montage des petits supports de notes sur pied rond ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E07586', 'entrance_id': '107586', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+10', 'plan_x': '1980.390000000', 'plan_z': '2964.470000000', 'game_x': '4814.390136719', 'game_y': '0.414119989', 'game_z': '2746.469970703', 'angle_rad': '0.244695167', 'sx': '1.293888835', 'sy': '1.058504343', 'sz': '1.145689637', 'threshold_x': '4812.969052887', 'threshold_z': '2752.161162720', 'outward_x': '-0.242260583', 'outward_z': '0.970211219', 'shell_width': '21.530310209', 'shell_depth': '11.731861886', 'ground_storey_height': '4.053013129', 'upper_storey_height': '3.291948507', 'storeys': '2', 'door_width': '2.924188766', 'door_height': '2.902418909', 'door_local_x': '0.000000000', 'door_local_z': '5.865930943', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=174
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
