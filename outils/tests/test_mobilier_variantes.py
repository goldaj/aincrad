"""Tests du contrat paramétrique de mobilier, en Python sans Blender."""
import importlib.util
import sys
from pathlib import Path
from dataclasses import replace
from math import pi
import unittest

P=Path(__file__).resolve().parents[1]/"plateau"/"mobilier_variantes.py"
spec=importlib.util.spec_from_file_location("mv",P)
m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)

class FauxInterieur:
    def __init__(self):self.series=[];self.appuis=[]
    def serie(self,nom,position,angle,fonction,s):self.series.append((nom,position,angle,fonction,s))
    def bloc(self,point,dimensions):self.appuis.append((point,dimensions))

class TestVariantes(unittest.TestCase):
    def setUp(self):self.t=m.Meuble("table","treteaux",1.65,.90,.88,170)
    def test_palette(self):
        for valeur in ("#ff0022","zz0012","11223344",123456,None):
            with self.assertRaises(ValueError):m.Palette(tissu=valeur)
    def test_dimensions(self):
        for vals in ((0,.8,.9),(1.6,float("nan"),.9),(1.6,.9,5),(True,.9,.9)):
            with self.assertRaises(ValueError):m.Meuble("table","treteaux",*vals,1)
        with self.assertRaises(ValueError):m.Meuble("table","coffre",1.5,.9,.9,1)
        with self.assertRaises(ValueError):m.Meuble("table","pied_central",2.3,.58,.9,1)
        self.assertEqual(len(m.VARIANTES),4)
        self.assertEqual(sum(len(x) for x in m.VARIANTES.values()),12)
    def test_choix_reproductible(self):
        a=m.choisir("table",1.65,.90,.88,42);b=m.choisir("table",1.65,.90,.88,42)
        self.assertEqual(a,b)
        self.assertEqual({m.choisir("table",1.65,.90,.88,i).variante for i in range(28)},set(m.VARIANTES["table"]))
        with self.assertRaises(ValueError):m.choisir("lit",1.4,2.1,5,42)
    def test_recoloration_et_echelle(self):
        a=self.t;b=replace(a,palette=m.Palette(tissu="ac1212"));c=replace(a,largeur=1.82)
        self.assertEqual(m.signature_structure(a),m.signature_structure(b))
        self.assertEqual(m.signature_structure(a),m.signature_structure(c))
        self.assertNotEqual(m.signature_modele(a),m.signature_modele(b))
        self.assertNotEqual(m.signature_modele(a),m.signature_modele(c))
    def test_structures_vraies(self):
        a=self.t
        selfs=[replace(a,variante=v) for v in m.VARIANTES["table"]]
        self.assertEqual(len({m.signature_structure(s) for s in selfs}),3)
        premier=m.signature_structure(a)
        self.assertEqual(premier,m.signature_structure(replace(a,graine=a.graine)))
        self.assertNotEqual(premier,m.signature_structure(replace(a,graine=a.graine+1)))
        self.assertEqual(len({m.signature_structure(replace(a,graine=s)) for s in range(100)}),100)
    def test_emprise(self):
        a=m.emprise(self.t,2,-1,0)
        self.assertEqual(a,(2,-1,1.65,.90))
        b=m.emprise(self.t,2,-1,pi/2,.10)
        self.assertAlmostEqual(b[2],1.10);self.assertAlmostEqual(b[3],1.85)
        self.assertFalse(m.separe(a,b));self.assertTrue(m.separe(a,m.emprise(self.t,4,-1)))
        with self.assertRaises(ValueError):m.emprise(self.t,0,0,marge=-1)
    def test_adaptateur(self):
        d=FauxInterieur()
        a,box=m.placer(d,self.t,1.5,-1.7,y=3.0,angle=pi/2)
        b,_=m.placer(d,self.t,4.0,-2.0)
        c,_=m.placer(d,replace(self.t,graine=171),6,-2)
        self.assertEqual(a,b);self.assertNotEqual(a,c);self.assertTrue(a.startswith("SerieMV"))
        self.assertEqual(len(d.series),3);self.assertEqual(len(d.appuis),3)
        self.assertAlmostEqual(d.appuis[0][0][1],3.44)
        self.assertAlmostEqual(d.appuis[0][1][0],.90)
        self.assertAlmostEqual(d.appuis[0][1][2],1.65)
        self.assertEqual(d.series[0][0]+"_0",a.removeprefix("Serie"))

if __name__=="__main__":unittest.main()
