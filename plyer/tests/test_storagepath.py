'''
TestStoragePath
===============

Tested platforms:

* macOS
* Windows
* Linux
'''

import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from plyer.tests.common import platform_import, PlatformTest


class TestStoragePath(unittest.TestCase):
    '''
    TestCase for plyer.storagepath.
    '''

    @PlatformTest('linux')
    def test_linux_localized_user_dirs(self):
        from plyer import storagepath

        with TemporaryDirectory() as tmp, patch.dict(os.environ, HOME=tmp):
            home = Path(tmp)
            (home / '.config').mkdir()
            (home / '.config' / 'user-dirs.dirs').write_text(
                'XDG_DOWNLOAD_DIR="$HOME/Descargas"\n'
            )
            for config_home in ('', 'relative'):
                with self.subTest(config_home=config_home), patch.dict(
                    os.environ, XDG_CONFIG_HOME=config_home
                ):
                    self.assertEqual(storagepath.get_downloads_dir(),
                                     str(home / 'Descargas'))
                    self.assertEqual(storagepath.get_music_dir(),
                                     str(home / 'Music'))

    @PlatformTest('linux')
    def test_linux_custom_xdg_config_home(self):
        from plyer import storagepath

        with TemporaryDirectory() as tmp, patch.dict(os.environ, HOME=tmp):
            config = Path(tmp) / 'settings'
            config.mkdir()
            (config / 'user-dirs.dirs').write_text(
                'XDG_DOCUMENTS_DIR="$HOME/Documentos"\n'
            )
            with patch.dict(os.environ, XDG_CONFIG_HOME=str(config)):
                self.assertEqual(storagepath.get_documents_dir(),
                                 str(Path(tmp) / 'Documentos'))

    @PlatformTest('macosx')
    def test_storagepath_macosx(self):
        '''
        Test macOS for plyer.storagepath.
        '''
        storagepath = platform_import(
            platform='macosx',
            module_name='storagepath'
        )

        self.assertIn('OSXStoragePath', dir(storagepath))
        storagepath = storagepath.instance()
        self.assertIn('OSXStoragePath', str(storagepath))

        path_format = 'file:///Users/'

        self.assertIn(path_format, storagepath.get_home_dir())
        self.assertIn('/', storagepath.get_root_dir())
        self.assertIn(path_format, storagepath.get_documents_dir())
        self.assertIn(path_format, storagepath.get_downloads_dir())
        self.assertIn(path_format, storagepath.get_videos_dir())
        self.assertIn(path_format, storagepath.get_music_dir())
        self.assertIn(path_format, storagepath.get_pictures_dir())
        self.assertIn(path_format, storagepath.get_application_dir())
        self.assertIn(path_format, storagepath.get_desktop_dir())

    @PlatformTest('win')
    def test_storagepath_windows(self):
        '''
        Test win for plyer.storagepath.
        '''
        storagepath = platform_import(
            platform='win',
            module_name='storagepath'
        )

        self.assertIn('WinStoragePath', dir(storagepath))
        storagepath = storagepath.instance()
        self.assertIn('WinStoragePath', str(storagepath))

        path_format = ':\\'

        self.assertIn(path_format, storagepath.get_home_dir())
        self.assertIn(path_format, storagepath.get_root_dir())
        self.assertIn(path_format, storagepath.get_documents_dir())
        self.assertIn(path_format, storagepath.get_downloads_dir())
        self.assertIn(path_format, storagepath.get_videos_dir())
        self.assertIn(path_format, storagepath.get_music_dir())
        self.assertIn(path_format, storagepath.get_pictures_dir())
        self.assertIn(path_format, storagepath.get_application_dir())


if __name__ == '__main__':
    unittest.main()
