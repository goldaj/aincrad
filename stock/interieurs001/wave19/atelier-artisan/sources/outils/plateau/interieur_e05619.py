"""E05619 — Atelier des réparateurs de porte-lampes à crochet ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E05619', 'entrance_id': '105619', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-982.590000000', 'plan_z': '2631.990000000', 'game_x': '1851.410034180', 'game_y': '0.829999983', 'game_z': '2413.989990234', 'angle_rad': '2.389530295', 'sx': '0.859999981', 'sy': '1.038730264', 'sz': '1.253448291', 'threshold_x': '1847.025836487', 'threshold_z': '2409.303295288', 'outward_x': '-0.683146314', 'outward_z': '-0.730281530', 'shell_width': '14.310399683', 'shell_depth': '12.835310503', 'ground_storey_height': '4.187121693', 'upper_storey_height': '3.230451120', 'storeys': '2', 'door_width': '1.943599957', 'door_height': '2.848198383', 'door_local_x': '0.000000000', 'door_local_z': '6.417655252', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=134
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
