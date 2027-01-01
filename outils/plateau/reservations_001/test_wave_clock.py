"""Coordination du poste. Toutes les références des essais restent locales."""
import subprocess
import threading
import time
import unittest
from unittest.mock import patch

from reserve_wave import WaveAudit, WriteGit, apply_wave, plan_wave, sha
from snapshot_batch import ObjectReader
from test_reserve_wave import Fixture, raw


class Horloge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f = Fixture()

    @classmethod
    def tearDownClass(cls):
        cls.f.close()

    def test_reseau_lent_meme_proposition(self):
        f = self.f
        run = subprocess.run
        calls = []

        def lent(cmd, **kw):
            if 'ls-remote' in cmd:
                calls.append(kw['timeout'])
                time.sleep(.13)
            return run(cmd, **kw)

        with WaveAudit(f.repo, separate_network=True) as g, patch('subprocess.run', lent):
            start = g.reader._deadline
            p = plan_wave(g, f.inventory, f.spec, f.spec_sha, f.main, f.reg, f.refs, f.proposal['events'])
            self.assertEqual(p, f.proposal)
            self.assertEqual(calls, [30] * 4)
            self.assertGreaterEqual(g.reader._deadline - start, .52)

    def test_aucun_changement_par_defaut(self):
        with WaveAudit(self.f.repo) as g:
            start = g.reader._deadline
            self.assertEqual(g.heads()[0], self.f.refs)
            self.assertEqual(g.reader._deadline, start)
            self.assertIs(type(g.writer()), WriteGit)

    def test_lectures_exclusives_et_budget_cumule(self):
        r = ObjectReader(self.f.repo, max_seconds=.45)
        avance = threading.Event()
        resultat = []
        def lire():
            avance.set()
            resultat.append(r.get(self.f.main, 'commit'))
        try:
            t = threading.Thread(target=lire)
            time.sleep(.15)
            with r.network_wait():
                t.start()
                self.assertTrue(avance.wait(1))
                time.sleep(.48)
                self.assertFalse(r.timed_out.is_set())
                self.assertFalse(resultat)
            t.join(1)
            self.assertEqual(len(resultat), 1)
            time.sleep(.15)
            with r.network_wait():
                time.sleep(.05)
            self.assertTrue(r.timed_out.wait(.24))
            with self.assertRaisesRegex(ValueError, 'deadline'):
                r.get(self.f.main, 'commit')
            with self.assertRaisesRegex(ValueError, 'deadline'):
                with r.network_wait():
                    self.fail("expired clock was rearmed")
        finally:
            r.close()

    def test_reentrance_refusee_avant_le_cache(self):
        with WaveAudit(self.f.repo, separate_network=True) as g:
            r = g.reader
            commit = r.get(self.f.main, 'commit')
            appels = (r.requests, r.hits)
            with r.network_wait():
                for oid in (self.f.main, self.f.reg):
                    with self.assertRaisesRegex(ValueError, "during network wait"):
                        r.get(oid, 'commit')
                with self.assertRaisesRegex(ValueError, "during network wait"), r.network_wait():
                    self.fail("attente imbriquée")
            self.assertEqual((r.requests, r.hits), appels)
            self.assertEqual(r.get(self.f.main, 'commit'), commit)

    def test_rupture_reseau_rearme(self):
        with WaveAudit(self.f.repo, separate_network=True) as g:
            with patch('subprocess.run', side_effect=subprocess.TimeoutExpired('git', 30)):
                with self.assertRaises(subprocess.TimeoutExpired):
                    g.heads()
            self.assertTrue(g.reader.timer.is_alive())
            self.assertEqual(g.heads()[0], self.f.refs)

    def test_derive_meme_sur_branche_etrangere(self):
        f = self.f
        with WaveAudit(f.repo, separate_network=True) as g:
            run = subprocess.run
            calls = []
            def deriver(cmd, **kw):
                p = run(cmd, **kw)
                if 'ls-remote' in cmd:
                    calls.append(1)
                    if len(calls) == 3:
                        p.stdout += (f.main + '\trefs/heads/autre\n').encode()
                return p
            with patch('subprocess.run', deriver), self.assertRaisesRegex(ValueError, 'refs advanced during snapshot'):
                plan_wave(g, f.inventory, f.spec, f.spec_sha, f.main, f.reg, f.refs)

    def test_ecriture_locale_bornee_sans_rejeu(self):
        f = Fixture()
        self.addCleanup(f.close)
        with WaveAudit(f.repo, separate_network=True) as g:
            receipt = raw(f.proposal)
            run = subprocess.run
            calls = []
            def mesurer(cmd, **kw):
                for key in ('ls-remote', 'push', 'fetch'):
                    if key in cmd:
                        self.assertEqual(kw['timeout'], 30)
                        calls.append(key)
                return run(cmd, **kw)
            with patch('subprocess.run', mesurer):
                result = apply_wave(g, g.writer(), f.inventory, f.spec, f.spec_sha, receipt, sha(receipt), f.main, f.reg, f.refs, True)
            self.assertTrue(result['only_registry_ref_changed'])
            self.assertEqual(calls.count('push'), 1)
            self.assertEqual(calls.count('fetch'), 1)
            self.assertEqual(calls.count('ls-remote'), 9)


if __name__ == '__main__':
    unittest.main()
