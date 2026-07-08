#! /usr/bin/env python3
# coding  : utf-8
# @Desc   : ShutterShell - IP Camera Security Testing Framework

#=================== 需放置于最开头 ====================
import warnings; warnings.filterwarnings("ignore")
from gevent import monkey; monkey.patch_all(thread=False)
#======================================================

import os
import sys
from multiprocessing import Process

from loguru import logger

from ShutterShell import get_config
from ShutterShell import Core
from ShutterShell.utils import color
from ShutterShell.utils import common
from ShutterShell.utils import get_parse
from ShutterShell.utils import log
from ShutterShell.utils import logo


def run():
    try:
        # logo
        for icon, font in zip(*logo):
            print(f"{color.yellow(icon, 'bright')}  {color.magenta(font, 'bright')}")

        # config
        config = get_config(get_parse())
        if not os.path.isdir(config.out_dir):
            os.mkdir(config.out_dir)
        # Always ensure snapshots directory exists
        snapshots_dir = os.path.join(config.out_dir, config.snapshots)
        if not os.path.isdir(snapshots_dir):
            os.mkdir(snapshots_dir)
        if not os.path.isfile(config.in_file):
            print(f"{color.red('the input file')} {color.yellow(config.in_file)} {color.red('does not exists!')}")
            sys.exit()

        # log 配置
        log.config_logger(os.path.join(config.out_dir, config.log), config.debug)

        # 任务进程
        p = Process(target=Core(config).run)
        if common.os_check() == 'windows':
            p.run()
        else:
            p.start()
            p.join()

    except KeyboardInterrupt:
        logger.warning('Ctrl + c was pressed')
        p.kill()
        sys.exit()

    except Exception as e:
        logger.error(e)
        print(f"{color.red('error occurred, see the')} {color.yellow(config.log)} "
              f"{color.red('for more information.')}")
        sys.exit()


if __name__ == '__main__':
    run()
