#!/usr/bin/env python3
"""Fake Data Generator - Generate test data instantly."""
import random, string, sys

class FakeGenerator:
    FIRST = ['张','李','王','刘','陈','杨','赵','黄','周','吴','林','郑','何','高','罗','孙','马','朱','胡','郭','徐','梁','宋','唐','许','韩','邓','冯','曹','彭']
    LAST = ['伟','芳','娜','敏','静','丽','强','磊','军','洋','勇','艳','杰','娟','涛','明','超','秀英','华','鹏','飞','婷','宇','浩','欣','雨','雪','晨','轩','辰']
    COMPANIES = ['字节跳动','阿里巴巴','腾讯','华为','小米','美团','京东','拼多多','百度','网易','快手','滴滴','携程','搜狐','新浪','知乎','B站','小红书','科大讯飞','商汤科技']
    STREETS = ['中山路','人民路','解放大道','建设路','胜利街','和平大道','解放路','东风路','长江大道','汉江路','南湖大道','光谷大道','高新大道','滨江大道','友谊路']
    DOMAINS = ['example.com','test.org','demo.net','fake.io','mock.dev','sample.app','dummy.xyz','placeholder.cc']
    
    def name(self, count=1):
        return [''.join(random.choice(self.FIRST) + random.choice(self.LAST) for _ in range(random.randint(1,2))) for _ in range(count)]
    
    def phone(self, count=1):
        prefix = random.choice(['138','139','136','137','135','150','151','152','157','158','159','182','183','187','188'])
        return [prefix + ''.join(random.choices(string.digits, k=8)) for _ in range(count)]
    
    def email(self, count=1):
        return [f"{''.join(random.choices(string.ascii_lowercase, k=8))}@{random.choice(self.DOMAINS)}" for _ in range(count)]
    
    def company(self, count=1):
        return [random.choice(self.COMPANIES) for _ in range(count)]
    
    def address(self, count=1):
        cities = ['北京','上海','广州','深圳','杭州','成都','武汉','南京','西安','重庆','苏州','天津']
        return [f"{random.choice(cities)}市{random.choice(self.STREETS)}{random.randint(1,999)}号" for _ in range(count)]
    
    def product_desc(self, count=1):
        templates = [
            "一款基于{}技术的{}产品，支持{}和{}功能，适用于{}场景。",
            "专为{}设计的{}解决方案，集成{}和{}模块，提升{}效率。",
            "{}驱动的{}平台，提供{}和{}服务，覆盖{}领域。"
        ]
        techs = ['AI','区块链','云原生','大数据','物联网','5G','边缘计算']
        products = ['智能','数字化','自动化','协同','分析','管理','监控']
        features = ['实时处理','智能推荐','自动同步','多端协作','数据可视化','权限管理']
        scenes = ['企业办公','在线教育','智慧医疗','智能制造','新零售','智慧城市']
        return [random.choice(templates).format(random.choice(techs), random.choice(products), random.choice(features), random.choice(features), random.choice(scenes)) for _ in range(count)]

def main():
    import json
    g = FakeGenerator()
    print(json.dumps({
        'names': g.name(3),
        'phones': g.phone(3),
        'emails': g.email(3),
        'companies': g.company(3),
        'addresses': g.address(3),
        'descriptions': g.product_desc(2),
    }, ensure_ascii=False, indent=2))

if __name__ == '__main__': main()
