"""全局配置项"""
import os
from collections import namedtuple

from .utils import net


_config = {
    'users': ['admin', 'root', 'user', 'support', 'test', 'supervisor', 'operator', 'manager'],
    'passwords': [
        # ==================== COMMON DEFAULTS ====================
        'admin', 'password', '1234', '12345', '123456', 'admin123', 'admin1234',
        'admin12345', 'admin123456', 'adminadmin', 'admin123123', 'password123',
        'password1', 'Password1', 'Password123',

        # ==================== NUMERIC PATTERNS ====================
        '111111', '666666', '888888', '000000', '999999', '123123', '123456789',
        '1234567890', '12345678', '1234567', '87654321', '112233', '121212',
        '102030', '202020', '321654', '654321', '987654', '012345',

        # ==================== HIKEVISION DEFAULTS ====================
        'Hik12345', 'hikvision', 'Hikvision123', 'hik12345', 'Hik123456',
        'hik123456', 'Hikvision@123', 'hik1234!', 'Hik@12345',
        '888999', '12345abc', 'abc12345',

        # ==================== DAHUA DEFAULTS ====================
        'admin888', 'admin666', 'admin999', 'admin2019', 'admin2020', 'admin2021',
        'admin2022', 'admin2023', 'admin2024', 'admin2025', 'admin2026',
        'admin1', 'admin12', 'admin1234', 'admin12345', 'admin123456',
        '888888', '666666', '4321', '43210', '7ujMko0vizxv',
        'vizxv', 'xc3511', 'ikwb', 'default', 'pass',

        # ==================== UNIVIEW DEFAULTS ====================
        'uniview', 'Uniview123', 'uniview123', 'admin888', 'admin666',
        'admin999', 'admin123', 'Admin@123',

        # ==================== AXIS DEFAULTS ====================
        'pass', 'MEADMIN', 'manadmin',

        # ==================== CP PLUS ====================
        'admin', '123456', 'admin123', 'password', 'cpplus', 'CPPLUS',
        'admin@123', 'Admin@123', 'admin1234', 'admin12345', 'admin123456',
        '12345678', '123456789', '1234567890', 'pass123', 'pass1234',
        'P@ssw0rd', 'P@ssword1', 'Welcome1', 'Welcome123',
        'cp@123', 'CP@123', 'cpplus123', 'Cpplus123',

        # ==================== PRAMA ====================
        'prama', 'Prama123', 'prama123', 'admin', '12345', '123456',
        'admin123', 'admin1234', 'admin12345', 'admin123456',
        'prama@123', 'Prama@123', 'prama1234',

        # ==================== TVT ====================
        'admin', '123456', '888888', '666666', 'admin123', 'admin1234',
        'tvt', 'TVT', 'tvt123', 'TVT123', 'admin888', 'admin666',
        'admin999', '12345678', '123456789', 'password', 'pass123',

        # ==================== JOVISION ====================
        'admin', '123456', 'admin123', 'jovision', 'Jovision123',
        'jovision123', 'admin888', 'admin666', 'admin999',
        '12345678', 'password', 'pass123', 'admin1234',

        # ==================== XIONGMAI ====================
        'admin', '123456', '888888', '666666', 'admin123', 'admin888',
        'admin666', 'admin999', 'xc3511', 'vizxv', 'ikwb',

        # ==================== FOSCAM ====================
        'admin', '1234', '123456', 'admin123', 'admin1234',
        'foscam', 'Foscam123', 'foscam123',

        # ==================== AVTECH ====================
        'admin', '123456', 'admin123', 'admin1234', 'avtech', 'Avtech123',

        # ==================== VIVOTEK ====================
        'admin', '123456', 'admin123', 'vivotek', 'Vivotek123',

        # ==================== REOLINK ====================
        'admin', '123456', 'admin123', 'reolink', 'Reolink123',

        # ==================== AMCREST ====================
        'admin', '123456', 'admin123', 'amcrest', 'Amcrest123',

        # ==================== SAMSUNG ====================
        'admin', '123456', 'admin123', 'samsung', 'Samsung123',
        '4321', 'admin1', 'pass1234',

        # ==================== PANASONIC ====================
        'admin', '12345', '123456', 'admin123', 'panasonic', 'Panasonic123',
        '1234', 'password',

        # ==================== SONY ====================
        'admin', '12345', '123456', 'admin123', 'sony', 'Sony123',
        'admin1234', 'pass1234',

        # ==================== BOSCH ====================
        'admin', '123456', 'admin123', 'bosch', 'Bosch123',
        'admin1234', 'pass1234',

        # ==================== PROFESSIONAL GRADE ====================
        # KBVision
        'admin', '123456', 'admin123', 'kbvision', 'KBVision123',
        # Pelco
        'admin', '123456', 'admin123', 'pelco', 'Pelco123', 'pelco123',
        # Arecont
        'admin', '123456', 'admin123', 'arecont', 'Arecont123',
        # IndigoVision
        'admin', '123456', 'admin123', 'indigo', 'Indigo123',
        # Avigilon
        'admin', '123456', 'admin123', 'avigilon', 'Avigilon123',
        # Vicon
        'admin', '123456', 'admin123', 'vicon', 'Vicon123',

        # ==================== COMMON WEAK PASSWORDS ====================
        'pass', 'Pass', 'PASS', 'pass1', 'pass12', 'pass123', 'pass1234',
        'pass12345', 'pass123456', 'Pass1', 'Pass12', 'Pass123',
        'Pass1234', 'Pass12345', 'Pass123456',
        'letmein', 'Letmein1', 'letmein123',
        'changeme', 'Changeme1', 'changeme123',
        'welcome', 'Welcome1', 'welcome123', 'Welcome123',
        'master', 'Master1', 'master123',
        'qwerty', 'Qwerty1', 'qwerty123', 'Qwerty123',
        'abc123', 'Abc123', 'abc1234', 'Abc1234',
        'password!', 'Password!', 'password@', 'Password@',
        'p@ssword', 'P@ssword', 'p@ss123', 'P@ss123',
        'iloveyou', 'Iloveyou1', 'sunshine', 'Sunshine1',
        'princess', 'Princess1', 'trustno1', 'Trustno1',
        'baseball', 'Football1', 'shadow1', 'Shadow1',
        'michael', 'Michael1', 'jennifer', 'Jennifer1',
        'thomas', 'Thomas1', 'charles', 'Charles1',
        'computer', 'Computer1', 'hello123', 'Hello123',

        # ==================== NUMERIC SEQUENCES ====================
        '1', '12', '123', '1234', '12345', '123456', '1234567', '12345678',
        '2', '22', '222', '2222', '22222', '222222',
        '3', '33', '333', '3333', '33333', '333333',
        '4', '44', '444', '4444', '44444', '444444',
        '5', '55', '555', '5555', '55555', '555555',
        '6', '66', '666', '6666', '66666', '666666',
        '7', '77', '777', '7777', '77777', '777777',
        '8', '88', '888', '8888', '88888', '888888',
        '9', '99', '999', '9999', '99999', '999999',
        '0', '00', '000', '0000', '00000', '000000',

        # ==================== DEVICE-SPECIFIC ====================
        'xc3511', 'vizxv', 'ikwb', '7ujMko0vizxv',
        'system123', 'root1234', 'admin123!', 'Admin123',
        'admin@', 'root@', 'user@',

        # ==================== MULTILINGUAL ====================
        '密码', '管理', 'admin密码', '密码123', '管理123',

        # ==================== PAKISTAN/INDIA SPECIFIC ====================
        'Fst1234+', 'Fst1234', 'Pak123', 'pak123', 'India123', 'india123',
        'test123', 'Test123', 'test1234', 'Test1234',
        'demo', 'Demo123', 'demo123', 'Demo1',
        'temp', 'Temp123', 'temp123',
        'guest', 'Guest123', 'guest123',
        'public', 'Public123', 'public123',
        'support', 'Support123', 'support123',
        'user', 'User123', 'user123',
        'test', 'Test1', 'Test12', 'Test123',
        'debug', 'Debug123', 'debug123',
        'maint', 'Maint123', 'maint123',
        'service', 'Service123', 'service123',
        'operator', 'Operator123', 'operator123',
        'supervisor', 'Supervisor123', 'supervisor123',
    ],
    'user_agent': net.get_user_agent(),  # to save time, we only get user agent once.
    'ports': [80, 81, 82, 83, 84, 85, 88, 443, 554, 2051, 8000, 8001, 8080, 8081, 8082, 8083, 8084, 8085, 8086, 8088, 8089, 8090, 8181, 8443, 8888, 9000, 37777, 49152, 55555],

    # rules
    'product': {},
    'rules': set(),

    # file & dir
    'log': 'log.txt',
    'not_vulnerable': 'not_vulnerable.csv',
    'vulnerable': 'results.csv',
    'snapshots': 'snapshots',

    # wechat
    'wxuid': '',
    'wxtoken': '',
}


def get_config(args=None):
    # 指纹规则
    Rule = namedtuple('Rule', ['product', 'path', 'val'])
    with open(os.path.join(os.path.dirname(__file__), 'rules.csv'), 'r') as f:
        for line in [l.strip() for l in f if l.strip()]:
            product, path, val = line.split(',')
            _config['rules'].add(Rule(product, path, val))
            _config['product'][product] = product

    # 组装命令行获取的参数值
    if args:
        for arg in (args := vars(args)):
            # 此处不要直接 if args[arg]，因为这样会导致空字符串也为 False
            if args[arg] is not None:
                # Handle credential files
                if arg == 'users' and args[arg]:
                    try:
                        with open(args[arg], 'r') as f:
                            _config['users'] = [line.strip() for line in f if line.strip()]
                        print(f"[+] Loaded {len(_config['users'])} users from {args[arg]}")
                    except Exception as e:
                        print(f"[!] Error loading users file: {e}")
                elif arg == 'passwords' and args[arg]:
                    try:
                        with open(args[arg], 'r') as f:
                            _config['passwords'] = [line.strip() for line in f if line.strip()]
                        print(f"[+] Loaded {len(_config['passwords'])} passwords from {args[arg]}")
                    except Exception as e:
                        print(f"[!] Error loading passwords file: {e}")
                else:
                    _config[arg] = args[arg]

    Config = namedtuple('config', _config.keys())
    return Config(**_config)
