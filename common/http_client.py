import requests
import yaml
import os
import time
import json

from flask import session


class HTTPCLIENT(object):
    def __init__(self):
        demo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        user_dir = os.path.join(demo_dir, "config", "user.yaml")
        with open(user_dir, "r",encoding='utf-8') as f:
            self.user_data = yaml.safe_load(f)
            self.base_url = self.user_data["base_url"]
            self.user_phone = self.user_data["user_phone"]
            self.headers = self.user_data["header"]


        self.params = {'sign': '358012500b287fbef30afeeb3499a5ba'}
        self.ht = int(time.time()*1000)
        self.session = requests.Session()
        self.session.headers.update(self.headers)




        self.data = {
            "h_zone_offset": 28800,
            "h_carrier": "permissionno",
            "h_dt": 1,
            "h_sdk_app": "hy",
            "code": "1212",
            "h_av": "11.2.4.2440",
            "region_code": 66,
            "h_test": True,
            "h_model": "iPhone 13",
            "h_province_code": 0,
            "h_ip": "54.251.216.156",
            "h_gender": 0,
            "h_loc": {
                "province": "",
                "h_lon": 0,
                "city": "",
                "h_lat": 0
            },
            "h_app": "me-live",
            "h_package": "com.imfunup.funup",
            "h_area_source": "overseas",
            "h_ch": "App Store",
            "h_area_region": "",
            "h_sys": "4F37A59C-D3AA-45D9-A62B-685FB85655C0",
            #"h_ts": 121221, #获取当前时间毫秒为单位
            "h_proxy": True,
            "h_nt": 1,
            "h_language": "en-US",
            "h_zone_abbreviation": "GMT+8",
            #"phone":22422420200 从用户池子拿去用户，依次填写
            "h_appid": "68086fu",
            "h_os": "26.299999",
            "h_city_code": 0,
            "h_zone_name": "Asia/Shanghai",
            "h_age": 0,
            "h_did": "4E9EFCE7-E212-4F93-AE3C-65C9DF35C11E",
            "h_vpn": False
            }

    def send_request(self,url,method,payload,params=None,**kwargs):
        base_url = self.base_url
        full_url = base_url + url

        if params is None:
            params = self.params

        if 'timeout' not in kwargs:
            kwargs['timeout'] = 10


        try:
            response = self.session.request(method=method, url=full_url, params=params, json=payload)
            if response.status_code == 200:
                print(f"接口请求成功：{response.url}{response.json()}")

            else:
                print(f'接口请求失败：{response.text[:200]}')
            return response
        except Exception as e:
            print(e)
            return None















