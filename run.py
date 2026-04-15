import os
import sys
import pytest
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def main():
    test_paths = [
        'testcases/test_login.py',
        'testcases/test_join_room.py'

    ]
    pytest_args = [
        '-v',
        '-s',
        '--tb=short',
        # '-n',
        # 'auto'
    ]+ test_paths

    exit_code = pytest.main(pytest_args)
    if exit_code == 0:
        print('测试通过')
    else:
        print('测试未通过')

if __name__ == '__main__':
    sys.exit(main())