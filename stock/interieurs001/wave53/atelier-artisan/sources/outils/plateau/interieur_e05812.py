"""E05812 — Maison-atelier de pots à couvercle à bouton biconique ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E05812', 'entrance_id': '105812', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+09', 'plan_x': '-2326.600000000', 'plan_z': '2664.020000000', 'game_x': '507.399993896', 'game_y': '0.785919964', 'game_z': '2446.020019531', 'angle_rad': '0.341386408', 'sx': '1.087222162', 'sy': '1.009619594', 'sz': '1.222413789', 'threshold_x': '505.304600220', 'threshold_z': '2451.917593994', 'outward_x': '-0.334793814', 'outward_z': '0.942291410', 'shell_width': '18.091376774', 'shell_depth': '12.517517199', 'ground_storey_height': '3.865833424', 'upper_storey_height': '3.139916936', 'storeys': '2', 'door_width': '2.457122086', 'door_height': '2.768376926', 'door_local_x': '0.000000000', 'door_local_z': '6.258758599', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=144
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
