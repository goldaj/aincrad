"""E09046 — Maison-atelier de montage des broches à trois anneaux ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E09046', 'entrance_id': '109046', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+11', 'plan_x': '-308.320000000', 'plan_z': '3214.490000000', 'game_x': '2525.679931641', 'game_y': '0.104039997', 'game_z': '2996.489990234', 'angle_rad': '-2.821150212', 'sx': '1.278888880', 'sy': '1.043514252', 'sz': '0.845689661', 'threshold_x': '2527.043801575', 'threshold_z': '2992.380469360', 'outward_x': '0.314986511', 'outward_z': '-0.949096148', 'shell_width': '21.280710962', 'shell_depth': '8.659862126', 'ground_storey_height': '3.995616070', 'upper_storey_height': '3.245329323', 'storeys': '2', 'door_width': '2.890288869', 'door_height': '2.861316078', 'door_local_x': '0.000000000', 'door_local_z': '4.329931063', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
