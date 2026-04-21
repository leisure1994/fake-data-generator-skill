# Fake Data Generator Skill

假姓名、手机号、地址、公司、邮箱、产品描述——测试数据秒生成。

## 用法

```python
from scripts.fake_generator import FakeGenerator
g = FakeGenerator()
g.name(5)          # → ['张伟', '李娜', ...]
g.phone(3)         # → ['138xxxx8888', ...]
g.email(2)         # → ['abc@example.com', ...]
g.address(1)       # → ['北京市中山路123号']
g.product_desc(3)  # → ['一款基于AI技术的智能产品...']
```

```bash
python scripts/fake_generator.py
```

## 赞助

- 爱发电: https://ifdian.net/a/leisure1994

## License

MIT
