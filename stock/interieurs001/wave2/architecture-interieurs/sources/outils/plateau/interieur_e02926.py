"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e02926'
SCENE='E02926'
ROW={'origin': 'E02926', 'entrance_id': '102926', 'model': 'Rue1', 'sx': '0.737222212', 'sy': '1.055696249', 'sz': '1.202586248', 'shell_width': '12.267377605', 'shell_depth': '12.314483184', 'ground_storey_height': '3.947248275', 'upper_storey_height': '3.283215334', 'storeys': '3', 'door_width': '1.369758870', 'door_height': '2.817653289', 'door_local_x': '0.000000000', 'threshold_x': '4492.383827820', 'threshold_z': '1920.921355591', 'outward_x': '0.390409777', 'outward_z': '-0.920641193'}
PROFILE=['Boulangerie des pains ronds', 'Pains ronds', 'boulanger spécialisé en pains ronds', 'pain_ronde', 'pain', 'desserte', 'tasses', '7b573b', 'bf9d6d', '7f6a58', 'ebd4aa', '665443', 'salon']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
