import logging
import os.path
from venv import logger

demo  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
log = os.path.join(demo, 'log')
if not os.path.exists(log):
    os.makedirs(log,exist_ok=True)

log_file = os.path.join(log, 'demo.log')
log_file.setLevel(logging.INFO)
