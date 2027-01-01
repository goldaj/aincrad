"""E05779 — Maison-atelier de montage de petits dessous-de-plat à trois bras ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E05779', 'entrance_id': '105779', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+09', 'plan_x': '509.070000000', 'plan_z': '2659.630000000', 'game_x': '3343.070068359', 'game_y': '0.789999962', 'game_z': '2441.629882812', 'angle_rad': '-2.439795750', 'sx': '0.769999994', 'sy': '1.021656036', 'sz': '1.077586242', 'threshold_x': '3346.631949768', 'threshold_z': '2437.416457214', 'outward_x': '0.645590994', 'outward_z': '-0.763683356', 'shell_width': '12.812799904', 'shell_depth': '11.034483122', 'ground_storey_height': '4.118295483', 'upper_storey_height': '3.177350273', 'storeys': '2', 'door_width': '1.740199987', 'door_height': '2.801380852', 'door_local_x': '0.000000000', 'door_local_z': '5.517241561', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=111
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
