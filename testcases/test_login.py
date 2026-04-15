import json
from common.http_client import HTTPCLIENT
import time
import pytest
import sys
import os

cl = HTTPCLIENT()

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common.global_vars import api_data

class TestLogin:
    def setup_method(self):
        self.client = cl
        self.payload = cl.data.copy()
        ht = int(time.time() * 1000)
        self.payload['h_ts'] = ht
        phones = cl.user_data['user_phone']
        for phone in phones:
            self.payload['phone'] = phone




    @pytest.mark.dependency(name= "test_login")
    def test_login(self):
        payload = self.payload
        method = 'POST'
        url = '/live/account/login_by_verify_code'

        login_response = cl.send_request(method=method,url=url,payload=payload)
        try:
            login_res_json = login_response.json()
            if login_res_json.get('ret') == 1:
                print(f'请求成功！ret={login_res_json.get('ret')}')
                resp_data = login_res_json['data']
                if 'token' in resp_data:
                    print(f'token:{resp_data.get("token")}')
                    api_data['token']= resp_data.get("token")
                else:
                    pass
                if 'mid' in resp_data:
                    print(f'mid:{resp_data.get("mid")}')
                    api_data['mid'] = resp_data.get("mid")
                else:
                    pass

            else:
                print(f'返回数据有误：{login_res_json}')
        except Exception as e:
            print(e)



        


