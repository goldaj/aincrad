"""E07670 — Maison-atelier de montage des pochettes à pompon ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E07670', 'entrance_id': '107670', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+10', 'plan_x': '-917.090000000', 'plan_z': '2979.400000000', 'game_x': '1916.910034180', 'game_y': '0.399999976', 'game_z': '2761.399902344', 'angle_rad': '2.704911266', 'sx': '0.788888895', 'sy': '1.012902856', 'sz': '1.114655153', 'threshold_x': '1914.496331787', 'threshold_z': '2756.228414917', 'outward_x': '-0.422934605', 'outward_z': '-0.906160206', 'shell_width': '13.127111215', 'shell_depth': '11.414068765', 'ground_storey_height': '3.785217972', 'upper_storey_height': '3.150127882', 'storeys': '3', 'door_width': '1.782888903', 'door_height': '2.777379631', 'door_local_x': '0.000000000', 'door_local_z': '5.707034383', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
