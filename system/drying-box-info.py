#!/usr/bin/env python3

import json
import serial
import os

from atomicwrites import atomic_write

output_dir = '/dev/shm'

with serial.Serial('/dev/ttyS4', 19200) as ser:
  while True:
    data = json.loads(ser.readline())
    result = data.get('result').get('drybox')
    result['weight'] = result.get('weight') * 10
    print(result)
    for k, v in result.items():
      with atomic_write(f'{output_dir}/drying_box_{k}', overwrite=True) as f:
        f.write(str(v))
