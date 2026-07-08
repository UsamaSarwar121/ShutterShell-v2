import os
import requests
from collections import namedtuple

from loguru import logger


class POCTemplate:

    level = namedtuple('level', 'high medium low')('高', '中', '低')
    poc_classes = []

    @classmethod
    def register_poc(cls, poc_class):
        cls.poc_classes.append(poc_class)

    def __init__(self, config):
        self.config = config
        # poc 名称 (直接用文件名或者另取一个名字)
        self.name = self.get_file_name(__file__)
        # poc 所针对的应用
        self.product = 'base'
        # 应用版本
        self.product_version = ''
        # 引用的 url
        self.ref = ''
        # 漏洞等级
        self.level = self.level.low
        # 描述
        self.desc = """"""
        # Session
        self.session = requests.Session()
        self.session.headers.update({'Connection': 'keep-alive', 'User-Agent': self.config.user_agent})

    def get_file_name(self, file):
        return os.path.basename(file).split('.')[0]

    def verify(self, ip, port):
        """用来验证是否存在该漏洞
        params:
        - ip: ip 地址, str
        - port: 端口号, str or num 

        return:
        - 验证成功的形式为 (ip, port, self.product, user, password, self.name)
        - 验证失败的形式为 None
        """
        pass

    def _snapshot(self, url, img_file_name, auth=None, retries=3) -> int:
        """下载 url 处的图片并保存到 file_name
        通过设置 stream=True 来友好地下载较大的媒体文件
        添加重试逻辑以提高成功率
        """
        img_path = os.path.join(self.config.out_dir, self.config.snapshots, img_file_name)

        # Skip if already exists
        if os.path.exists(img_path) and os.path.getsize(img_path) > 0:
            return 1

        for attempt in range(retries):
            try:
                if auth:
                    res = self.session.get(url, auth=auth, timeout=self.config.timeout, verify=False, stream=True)
                else:
                    res = self.session.get(url, timeout=self.config.timeout, verify=False, stream=True)

                if res.status_code == 200:
                    content_type = res.headers.get('Content-Type', '')
                    # Check if it's an image
                    if 'image' in content_type or 'jpeg' in content_type or 'jpg' in content_type or 'png' in content_type:
                        with open(img_path, 'wb') as f:
                            for content in res.iter_content(10240):
                                f.write(content)
                        # Verify file size
                        if os.path.getsize(img_path) > 100:
                            return 1
                        else:
                            os.remove(img_path)
                    elif 'head' not in res.text[:100].lower():
                        # Try to save anyway if it doesn't look like HTML
                        with open(img_path, 'wb') as f:
                            for content in res.iter_content(10240):
                                f.write(content)
                        if os.path.getsize(img_path) > 100:
                            return 1
                        else:
                            os.remove(img_path)
            except Exception as e:
                logger.debug(f"Snapshot attempt {attempt + 1} failed: {e}")
                if attempt < retries - 1:
                    import time
                    time.sleep(0.5)

        return 0

    def exploit(self, results: tuple) -> int:
        """利用, 主要是获取 snapshot
        params:
        - results: self.verify 验证成功时的返回结果
        return:
        - 返回一个数, 代表获取了几张截图, 一般为 1 或 0
        """
        url = ''
        img_file_name = ''
        return self._snapshot(url, img_file_name)