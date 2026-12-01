import unittest
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from test_connection import test_directory
from test_play_flow import ImmediateThread
from launcher.app import Application

class PreserveClientTests(unittest.TestCase):
    def test_default_and_persistence(self):
        with test_directory() as root:
            app=Application(root/'settings')
            self.assertFalse(app.skip_client_updates)
            app.change_skip_client_updates(True)
            app.change_environment('development')
            self.assertTrue(Application(root/'settings').skip_client_updates)
            app.change_environment('cloud')
            self.assertTrue(app.skip_client_updates)
            app.change_skip_client_updates(False)
            self.assertFalse(Application(root/'settings').skip_client_updates)

    def test_no_update_play_and_connection_both_realms(self):
        for environment in ('cloud','development'):
            for action in ('play','connection'):
                with self.subTest(environment=environment,action=action),test_directory() as root,ExitStack() as stack:
                    (root/'Ascension.exe').write_bytes(b'fixture')
                    (root/'patch-E.MPQ').write_bytes(b'local candidate')
                    app=Application(root/'settings');app.channel='area52';app.client=str(root)
                    app.environment=environment;app.skip_client_updates=True
                    stack.enter_context(patch('launcher.app.threading.Thread',ImmediateThread))
                    stack.enter_context(patch('launcher.app.updater.ensure_closed'))
                    for name in ('updater.latest','updater.install','cache_repair.repair','baseline.compare'):
                        stack.enter_context(patch('launcher.app.'+name,side_effect=AssertionError('Client update path reached')))
                    configure=stack.enter_context(patch.object(app,'configure_realm'))
                    launcher_update=stack.enter_context(patch('launcher.selfupdate.startup',return_value=False))
                    launch=stack.enter_context(patch('launcher.app.subprocess.Popen'))
                    app.start(action)
                    self.assertEqual(app.error,'');configure.assert_called_once()
                    self.assertEqual(launch.call_count,int(action=='play'))
                    self.assertEqual(launcher_update.call_count,int(action=='play'))
                    self.assertEqual((root/'patch-E.MPQ').read_bytes(),b'local candidate')

    def test_busy_invalid_and_save_failure(self):
        with test_directory() as root:
            app=Application(root/'settings')
            with self.assertRaises(ValueError):app.change_skip_client_updates('false')
            app.busy=True
            with self.assertRaises(ValueError):app.change_skip_client_updates(True)
            app.busy=False
            with patch.object(app,'save_settings',side_effect=OSError('fixture')),self.assertRaises(OSError):app.change_skip_client_updates(True)
            self.assertFalse(app.skip_client_updates)

    def test_explicit_update_is_blocked(self):
        with test_directory() as root:
            app=Application(root/'settings');app.channel='area52';app.skip_client_updates=True
            with self.assertRaisesRegex(ValueError,'Turn off Skip'):app.start('update')

    def test_running_game_blocks_connection(self):
        with test_directory() as root:
            (root/'Ascension.exe').write_bytes(b'fixture')
            app=Application(root/'settings');app.channel='area52';app.client=str(root)
            with patch('launcher.app.threading.Thread',ImmediateThread),patch('launcher.app.updater.ensure_closed',side_effect=ValueError('Game open')),patch.object(app,'configure_realm') as configure:
                app.start('connection')
                self.assertIn('Game open',app.error);configure.assert_not_called()

    def test_skip_does_not_bypass_launcher_handoff(self):
        with test_directory() as root:
            (root/'Ascension.exe').write_bytes(b'fixture')
            app=Application(root/'settings');app.channel='area52';app.client=str(root);app.skip_client_updates=True
            with patch('launcher.app.threading.Thread',ImmediateThread),patch('launcher.selfupdate.startup',return_value=True) as update,patch.object(app,'configure_realm') as configure,patch('launcher.app.subprocess.Popen') as launch:
                app.start('play')
                update.assert_called_once();configure.assert_not_called();launch.assert_not_called()
