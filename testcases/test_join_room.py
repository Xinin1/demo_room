from common.http_client import HTTPCLIENT
import time
import pytest
import sys
import os
import allure

cl = HTTPCLIENT()
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common.global_vars import api_data, get_room_data


class TestJoinRoom:

    def setup_method(self):
        self.data = get_room_data
        if self.data is None:
            print(f"\n警告: 无法获取 'get_room_data'，api_data 当前内容为: {api_data}")
            pytest.skip("测试数据 'get_room_data' 缺失或为 None")
            return
        self.payload = self.data.copy()
        ht = int(time.time() * 1000)
        self.payload['h_ts'] = ht
        self.mid = api_data.get('mid')
        self.token = api_data.get('token')
        self.payload['h_m'] = self.mid
        self.payload['token'] = self.token


    @pytest.mark.dependency(depends=['test_login'],scope="session")
    @pytest.mark.dependency(name="test_get_room")
    def test_get_room(self):
        url = '/live/room/start_config'
        method = 'POST'
        payload = self.payload
        print(f'请求参数：{payload}')

        get_room_response = cl.send_request(method=method, url=url, payload=payload)
        try:
            room_response_json = get_room_response.json()
            if room_response_json['ret'] == 1:
                print(f'请求成功：ret={room_response_json.get("ret")}')
                print(f'用户房间id：{room_response_json.get('data').get('config').get("user_create_room_id")}')
                api_data['room_id'] = room_response_json.get('data').get('config').get("user_create_room_id")
            else:
                print(f'请求失败：{room_response_json}')
        except Exception as e:
            print(f'请求参数错误：{e}')

    @pytest.mark.dependency(depends=['test_login','test_get_room'],scope="session")
    def test_join_v3(self):
        url = '/live/room/join_v3'
        method = 'POST'
        payload = self.payload
        payload['room_id'] = api_data['room_id']
        print(f'请求参数：{payload}')

        join_v3_response = cl.send_request(method=method, url=url, payload=payload)
        try:
            join_v3_response = join_v3_response.json()
            if join_v3_response['ret'] == 1:
                print(f'请求成功：ret = {join_v3_response.get("ret")}')
                print(f'用户进入房间：room_id = {join_v3_response.get("data").get("room_id")}')
            else:
                print(f'请求参数有误：{join_v3_response}')
        except Exception as e:
            print(f'报错：{join_v3_response}')













